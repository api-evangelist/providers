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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Kundlit Agentic Access
  operation_count: 18
  slug: kundlit-com-agentic-access
  summary_line: 18 operations · 18 acting
api_count: 1
apis:
- baseURL: https://kundlit.com
  baseurl_source: declared
  description: The Astro API from Kundlit — 18 operation(s) for astro.
  name: Kundlit Astro API
  slug: kundlit-com-astro-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/kundlit-com/agentic-access/kundlit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kundlit-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kundlit-com/rules/kundlit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kundlit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kundlit-com/errors/kundlit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kundlit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kundlit-com/conformance/kundlit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kundlit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kundlit-com/llms/kundlit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kundlit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kundlit-com/well-known/kundlit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kundlit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kundlit-com/hosts/kundlit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kundlit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kundlit-com/vendors/kundlit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kundlit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kundlit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kundlit.com/privacy
- group: start
  title: ''
  type: Login
  url: https://kundlit.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://kundlit.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://kundlit.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/kundlit-com/security/kundlit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kundlit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kundlit.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kundlit.com/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Kundlit is a Vedic astrology platform that pairs a precision astronomy engine with the classical Sanskrit corpus. It offers personal Vedic astrology services, including kundali analysis, gemstone recommendations, gun milan, and varshaphala, delivering readings within 4-7 days and citing original sources. Operated by DATCRAZY LLP from Raipur, India, Kundlit emphasizes AI-assisted, shastra-rooted insights.
image: https://kundlit.com/social/default.en.jpg
layout: provider
modified: '2026-11-14'
name: Kundlit
nav: Providers
network: true
overview: 'Kundlit publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Astro API. Tagged areas include Astrology, Vedic, Artificial Intelligence, India, and Personal.


  The Kundlit catalog on APIs.io includes 1 Spectral governance ruleset.


  Kundlit''s developer surface includes engineering blog, API reference, and 14 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Kundlit API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: kundlit-com-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 15.6
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kundlit-com/kundlit-com-2026-12-08T223606.png
security:
- kind: domain-security
  name: Kundlit Domain Security
  slug: kundlit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kundlit-com
tags:
- Astrology
- Vedic
- Artificial Intelligence
- India
- Personal
website: https://kundlit.com/
---
