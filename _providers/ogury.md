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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ogury API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Ogury API
  slug: ogury-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/ogury/rules/ogury-rules.yml
  title: ''
  type: Spectral
  url: rules/ogury-rules.yml
- group: design
  href: https://artifacts.apis.io/ogury/vocabulary/ogury-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ogury-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ogury/conformance/ogury-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogury-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ogury/llms/ogury-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogury-llms.txt
- group: agent
  href: https://artifacts.apis.io/ogury/well-known/ogury-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ogury-well-known.yml
- group: other
  href: https://artifacts.apis.io/ogury/hosts/ogury-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ogury-hosts.yml
- group: other
  href: https://artifacts.apis.io/ogury/vendors/ogury-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ogury-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ogury.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.ogury.com/ogury-one
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ogury.com/privacy-policies/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ogury.com/resources/press
- group: company
  title: ''
  type: Blog
  url: https://www.ogury.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.ogury.com/ogury-one/getting-started/llms.txt
- group: auth
  href: https://artifacts.apis.io/ogury/security/ogury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogury-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ogury.com
coverage:
  checked: '2026-12-17'
  detail: The Ogury website provides marketing pages but no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.ogury.com/platform
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Ogury is a global ad‑tech company that provides a Persona Intelligence Engine and the SONA platform to help brands, agencies, media owners and DSPs understand audience behavior across channels. Their solutions enable consistent audience strategies, measurable growth, and data‑driven activation, backed by a privacy‑first approach and a range of resources such as blogs, case studies, and a climate‑commitments report.
image: https://www.ogury.com/wp-content/uploads/2026/06/Social-Share-1.png
layout: provider
modified: '2026-12-17'
name: Ogury
nav: Providers
network: true
overview: 'Ogury is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Marketing, Data Analytics, and Privacy.


  The Ogury catalog on APIs.io includes 1 Spectral governance ruleset.


  Ogury''s developer surface includes support, engineering blog, getting-started guide, and 12 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Ogury API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: ogury-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ogury Domain Security
  slug: ogury-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ogury
tags:
- Company
- AdTech
- Marketing
- Data Analytics
- Privacy
website: https://ogury.com
---
