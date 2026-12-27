---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Business immigration platform API (no public spec found).
  name: Gale API
  slug: gale-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gale/plans/gale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gale-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gale/llms/gale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gale-llms.txt
- group: auth
  href: https://artifacts.apis.io/gale/well-known/gale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gale-security.txt
- group: agent
  href: https://artifacts.apis.io/gale/well-known/gale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gale-well-known.yml
- group: other
  href: https://artifacts.apis.io/gale/hosts/gale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gale-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galevisa.com/terms
- group: auth
  title: ''
  type: Security
  url: https://galevisa.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galevisa.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://galevisa.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://galevisa.com/press
- group: company
  title: ''
  type: Blog
  url: https://galevisa.com/blog
- group: auth
  href: https://artifacts.apis.io/gale/security/gale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gale/security/gale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://galevisa.com
coverage:
  checked: '2026-12-16'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://app.galevisa.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Gale is a business immigration technology platform that pairs purpose‑built software with a network of experienced immigration attorneys, enabling businesses to sponsor H‑1B, O‑1A, L‑1, TN, E‑3 and green card cases faster and with full visibility. The platform offers tools for intake, case management, and filing, simplifying complex immigration processes for employers.
image: https://galevisa.com/og/home.png
layout: provider
modified: '2026-12-16'
name: Gale
nav: Providers
network: true
overview: 'Gale is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Immigration, Business Immigration, Visa Services, and Legal Tech.


  Gale''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Gale Plans Pricing
  plan_count: 15
  slug: gale-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gale Domain Security
  slug: gale-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gale Vulnerability Disclosure
  slug: gale-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gale
tags:
- Immigration
- Business Immigration
- Visa Services
- Legal Tech
website: https://galevisa.com
---
