"""One entry point. Offline mode preserves the last real GitHub snapshot."""
import argparse
import xml.etree.ElementTree as ET
from generate_cards import ASSETS, generate_header, generate_about, generate_footer
from dynamic_cards import generate_dynamic_cards, generate_projects
from contributions import generate_contributions
from visual_enhancements import generate_enhanced_tech_stack, generate_enhanced_personal
from animations import generate_animated_header, generate_ocean, generate_snake
from lifestyle_cards import generate_lifestyle
from spotify_api import generate_spotify
from achievements import generate_achievements
from animated_gifs import generate_gifs

FILES='header about recent-commits tech-stack stats languages contributions projects personal footer animated-header spotify contribution-snake pixel-ocean gaming anime visitors encebollado achievements'.split()
def main():
    p=argparse.ArgumentParser(); p.add_argument('--offline',action='store_true'); args=p.parse_args()
    generate_header(); generate_about(); generate_footer()
    if not args.offline:
        generate_dynamic_cards(); generate_contributions()
    else: generate_projects()
    generate_enhanced_tech_stack(); generate_enhanced_personal()
    generate_lifestyle(); generate_spotify(args.offline); generate_achievements()
    generate_animated_header(); generate_ocean(); generate_snake(); generate_gifs()
    for f in FILES: ET.parse(ASSETS/(f+'.svg'))
    print(f'[OK] {len(FILES)} SVG cards validated.')
if __name__=='__main__': main()
