# AIsa-Skills

Community-built skills for AIsa agents and its unified API.

## Skills

| Skill | Description |
| --- | --- |
| [x-twitter-scraper](x-twitter-scraper/) | Structured X/Twitter data, REST, remote MCP, exports, monitoring, and approved publishing through Xquik |

## Contributing

Place each skill in its own top-level directory. Every skill must contain a
`SKILL.md` file with YAML frontmatter and non-empty `name` and `description`
fields. Add a README when setup or usage needs more explanation.

Run the repository validator before opening a pull request:

```bash
python3 -m unittest discover -s tests
python3 scripts/validate_skills.py
```
