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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page listed at https://www.makechoice.org/api (404), no machine‑readable spec found.
  name: MakeChoice API
  slug: makechoice-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/makechoice-org/llms/makechoice-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makechoice-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/makechoice-org/well-known/makechoice-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makechoice-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/makechoice-org/hosts/makechoice-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makechoice-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makechoice.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makechoice.org/privacy
- group: start
  title: ''
  type: Login
  url: https://www.makechoice.org/login
- group: company
  title: ''
  type: Blog
  url: https://www.makechoice.org/blog
- group: auth
  href: https://artifacts.apis.io/makechoice-org/security/makechoice-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makechoice-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makechoice.org/
coverage:
  checked: '2026-11-18'
  detail: API reference page https://www.makechoice.org/api returns 404, and no OpenAPI/AsyncAPI/GraphQL spec is available on discovered hosts.
  evidence:
  - status: 404
    url: https://api.makechoice.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MakeChoice is a nonprofit organization founded in 2014 in the Bay Area, California. It runs food banks, prepares meals, trains mentors, tutors students, supports shelters, and advocates for mental health. The mission is to proactively prevent problems by helping individuals make better choices, offering programs such as food security, shelter support, health and wellness, education, mentorship, and AI‑enabled community initiatives. With over 15,000 monthly active users, 450+ volunteers, and dozens of community partners, MakeChoice aims to nourish bodies, heal communities, and transform lives through holistic, whole‑person support.
image: https://makechoice.org/images/mcf-og-share.jpg?v=20260806f
layout: provider
modified: '2026-11-18'
name: MakeChoice
nav: Providers
network: true
overview: 'MakeChoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Community, Health, Education, and Food.


  MakeChoice''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makechoice-org/makechoice-org-2026-12-08T225834.png
security:
- kind: domain-security
  name: MakeChoice Domain Security
  slug: makechoice-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: makechoice-org
tags:
- Non-Profit
- Community
- Health
- Education
- Food
website: https://makechoice.org/
---
