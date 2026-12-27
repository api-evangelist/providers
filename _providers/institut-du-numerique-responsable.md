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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/institut-du-numerique-responsable/llms/institut-du-numerique-responsable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/institut-du-numerique-responsable-llms.txt
- group: other
  href: https://artifacts.apis.io/institut-du-numerique-responsable/hosts/institut-du-numerique-responsable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/institut-du-numerique-responsable-hosts.yml
- group: build
  href: https://artifacts.apis.io/institut-du-numerique-responsable/packages/institut-du-numerique-responsable-packages.yml
  title: ''
  type: SDKs
  url: packages/institut-du-numerique-responsable-packages.yml
- group: build
  href: https://artifacts.apis.io/institut-du-numerique-responsable/packages/institut-du-numerique-responsable-packages.yml
  title: ''
  type: Packages
  url: packages/institut-du-numerique-responsable-packages.yml
- group: auth
  href: https://artifacts.apis.io/institut-du-numerique-responsable/security/institut-du-numerique-responsable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/institut-du-numerique-responsable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://institutnr.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Institut-du-Numerique-Responsable
- group: commercial
  title: ''
  type: TermsOfService
  url: https://institutnr.org/mentions-legales
- group: company
  title: ''
  type: Blog
  url: https://institutnr.org/inr-tous-les-articles
- group: operate
  title: ''
  type: Support
  url: https://institutnr.org/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/green-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/claude_skill_accessibilite
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/green-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/green-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/green-vibe
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/institut-du-numerique-responsable/perf-sentinel-claude
coverage:
  checked: '2026-11-24'
  detail: INR is a French responsible-IT association whose site institutnr.org is a WordPress brochure (only the generic wp-json CMS endpoint) and api.institutnr.org does not resolve; its machine-facing output is open-source tooling and agent skills on GitHub, not a hosted API.
  evidence:
  - status: 200
    url: https://institutnr.org/
  - status: 403
    url: https://institutnr.org/openapi.json
  - status: 200
    url: https://institutnr.org/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: 'The Institut du Numérique Responsable (INR) is a French non-profit association created in 2018 as an extension of the Club Green IT. It promotes responsible and sustainable IT: Green IT, digital sobriety, eco-design (RGESN), accessibility, inclusion and responsible AI, publishing guides, charters, training, labels and open-source tools such as perf-sentinel, nr-analysis-cli and agent skills for code assistants. It does not run a public developer API.'
image: https://institutnr.org/favicon.ico
layout: provider
modified: '2026-11-24'
name: Institut du Numérique Responsable
nav: Providers
network: true
overview: 'Institut du Numérique Responsable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Green IT, Sustainability, and Eco-Design.


  Institut du Numérique Responsable''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.1
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/institut-du-numerique-responsable/institut-du-numerique-responsable-2026-12-08T220822.png
security:
- kind: domain-security
  name: Institut du Numérique Responsable Domain Security
  slug: institut-du-numerique-responsable-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: institut-du-numerique-responsable
tags:
- Company
- Non-Profit
- Green IT
- Sustainability
- Eco-Design
- Responsible AI
- Open Source
website: https://institutnr.org/
---
