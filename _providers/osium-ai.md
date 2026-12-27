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
- group: other
  href: https://artifacts.apis.io/osium-ai/hosts/osium-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/osium-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/osium-ai/security/osium-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osium-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osium.ai/
- group: start
  title: ''
  type: Login
  url: https://osium.ai/login-to-speed-up-your-materials-innovation/
- group: start
  title: ''
  type: SignUp
  url: https://osium.ai/login-to-speed-up-your-materials-innovation/register/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osiumai
coverage:
  checked: '2026-12-23'
  detail: osium.ai is a WordPress marketing site fronting a logged-in materials-AI web platform; its sitemap, navigation and pages link no API docs, developer portal, SDK or contract, and /llms.txt, /openapi.json and docs.osium.ai do not resolve to anything.
  evidence:
  - status: 200
    url: https://osium.ai/
  - status: 200
    url: https://osium.ai/page-sitemap.xml
  - status: 404
    url: https://osium.ai/openapi.json
  - status: 404
    url: https://osium.ai/llms.txt
  - status: 404
    url: https://osium.ai/docs/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Osium AI is a Paris-based materials-science software company (Y Combinator Summer 2023) whose AI-powered platform helps materials R&D engineers speed up development cycles from discovery to characterization and synthesis: accelerated microscopic image analysis, materials property prediction and materials inverse design for alloys, composites, polymers, inks and coatings. The product is a logged-in web platform; no public developer API, SDK or API documentation is published.'
image: https://osium.ai/wp-content/uploads/2023/06/cropped-cropped-Logo-1-1.jpg
layout: provider
modified: '2026-12-23'
name: Osium AI
nav: Providers
network: true
overview: 'Osium AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Materials Science, and Research and Development.


  Osium AI''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Osium AI Domain Security
  slug: osium-ai-domain-security
  summary_line: DMARC
slug: osium-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Materials Science
- Research and Development
- Manufacturing
website: https://osium.ai/
---
