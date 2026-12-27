---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.onibi.gg/blog/
- group: auth
  href: https://artifacts.apis.io/onibi/security/onibi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onibi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onibi.gg/
- group: other
  title: 'Tomo: Endless Blue'
  type: Product
  url: https://www.tomoendlessblue.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://www.onibi.gg/contact.html
- group: company
  title: ''
  type: Careers
  url: https://www.onibi.gg/career.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tomoendlessblue.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tomoendlessblue.com/en/privacy-policy/
- group: operate
  title: Tomo Discord
  type: Community
  url: https://discord.gg/tomoendlessblue
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onibigg
- group: company
  title: ''
  type: Twitter
  url: https://x.com/onibigg
- group: other
  title: ''
  type: Steam
  url: https://store.steampowered.com/app/3301510/Tomo_Endless_Blue/
- group: other
  title: ''
  type: Kickstarter
  url: https://www.kickstarter.com/projects/1891746870/tomoendlessblue
- group: other
  title: ''
  type: LinkTree
  url: https://linktr.ee/TomoEndlessBlue
- group: agent
  href: https://artifacts.apis.io/onibi/llms/onibi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onibi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/onibi/terms/onibi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onibi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onibi/privacy/onibi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onibi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onibi/eligibility/onibi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onibi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onibi/data-license/onibi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onibi-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: 'Onibi is a pre-release consumer game studio whose entire web presence is three static pages (Studio, Career, Contact) plus a nine-language marketing site for the unreleased Tomo: Endless Blue — the Steam page promises the game will be moddable but no modding API, SDK or developer documentation exists yet, and the only HTTP API on any Onibi host is /api/ on the product site, which its own robots.txt disallows; onibi.gg answers HTTP 200 with the same 43KB homepage for /openapi.json and every other probed path, so its 200s are soft-404s, while tomoendlessblue.com returns real 404s for all of them.'
  evidence:
  - status: 200
    url: https://www.onibi.gg/openapi.json
  - status: 404
    url: https://www.tomoendlessblue.com/.well-known/agent-card.json
  - status: 200
    url: https://www.tomoendlessblue.com/robots.txt
  - status: 404
    url: https://api.github.com/orgs/onibi
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'Onibi (Onibi inc.) is a video game studio founded in 2023 by Benjamin Devienne, with a distributed team in San Francisco, London and Bordeaux drawn from Blizzard, Riot, Ubisoft, EA and Rockstar. Its first title is Tomo: Endless Blue, a procedurally generated monster-taming voxel sandbox open world announced for Steam and funded through a Kickstarter campaign plus roughly $6.5M in seed capital from SeaX Ventures, Serena, Octopus Ventures and Pix Capital. Onibi is a consumer game studio, not an API provider: as of August 2026 the game is unreleased and the studio publishes no developer portal, API reference, SDK or machine-readable specification. The Steam page states an intent to keep the game moddable, but no modding API, tooling or documentation has been published yet, so there is nothing machine-readable to catalog.'
image: https://onibi.gg/unfurl/onibi_studio.png
layout: provider
modified: '2026-10-06'
name: Onibi
nav: Providers
network: true
overview: 'Onibi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Game Development, Game Studio, and Sandbox MMO.


  Onibi''s developer surface includes engineering blog and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onibi/onibi-2026-09-02T150846.png
security:
- kind: domain-security
  name: Onibi Domain Security
  slug: onibi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: onibi
tags:
- Company
- Video Games
- Game Development
- Game Studio
- Sandbox MMO
- User Generated Content
- Procedural Generation
- Entertainment
- Consumer Software
website: https://www.onibi.gg/
---
