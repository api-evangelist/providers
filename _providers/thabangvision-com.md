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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ThabangVision Agentic Access
  operation_count: 1
  slug: thabangvision-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.thabangvision.com
  baseurl_source: declared
  description: The Rentals API from ThabangVision — 1 operation(s) for rentals.
  name: ThabangVision Rentals API
  slug: thabangvision-com-rentals-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/thabangvision-com/agentic-access/thabangvision-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thabangvision-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thabangvision-com/rules/thabangvision-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thabangvision-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/thabangvision-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thabangvision-com/conformance/thabangvision-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thabangvision-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thabangvision-com/llms/thabangvision-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thabangvision-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thabangvision-com/hosts/thabangvision-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thabangvision-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thabangvision-com/vendors/thabangvision-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thabangvision-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.thabangvision.com/press
- group: start
  title: ''
  type: Login
  url: https://www.thabangvision.com/login
- group: auth
  href: https://artifacts.apis.io/thabangvision-com/security/thabangvision-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thabangvision-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thabangvision.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thabangvision.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://www.thabangvision.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thabangvision.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thabangvision.com/legal
created: '2026-11-25'
description: ThabangVision is a Johannesburg‑based rental service offering professional camera, lighting, and audio equipment to creatives. Users can browse gear, book rentals online, and have items delivered or collect them at designated locations. The platform also provides studio spaces and full‑service shoots, handling equipment logistics and post‑production. It emphasizes flexible pricing, no‑deposit rentals after ID verification, and a pay‑only‑when‑you‑book model, catering to photographers, videographers, and event producers across South Africa.
image: https://www.thabangvision.com/api/og?title=ThabangVision+%7C+Rent+camera+gear+in+Johannesburg
layout: provider
modified: '2026-11-25'
name: ThabangVision
nav: Providers
network: true
overview: 'ThabangVision publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rentals API. Tagged areas include Rentals, Photography, Video, Equipment, and South Africa.


  The ThabangVision catalog on APIs.io includes 1 Spectral governance ruleset.


  ThabangVision''s developer surface includes pricing and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: ThabangVision API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: thabangvision-com-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 29.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.9
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ThabangVision Domain Security
  slug: thabangvision-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: catalogue
  slug: thabangvision-com-catalogue
  url: https://artifacts.apis.io/thabangvision-com/skills/thabangvision-com-catalogue.md
slug: thabangvision-com
tags:
- Rentals
- Photography
- Video
- Equipment
- South Africa
website: https://www.thabangvision.com/
---
