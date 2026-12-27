---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Calcupedia offers an embeddable calculator widget API documented on their website, but no machine‑readable contract was found.
  name: Calcupedia API
  slug: calcupedia-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/calcupedia-io/plans/calcupedia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calcupedia-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/calcupedia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/calcupedia-io/llms/calcupedia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calcupedia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/calcupedia-io/well-known/calcupedia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calcupedia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/calcupedia-io/hosts/calcupedia-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calcupedia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/calcupedia-io/vendors/calcupedia-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calcupedia-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calcupedia.io/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://calcupedia.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calcupedia.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://calcupedia.io/pricing
- group: start
  title: ''
  type: Login
  url: https://calcupedia.io/login
- group: company
  title: ''
  type: Blog
  url: https://calcupedia.io/blog
- group: auth
  href: https://artifacts.apis.io/calcupedia-io/security/calcupedia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calcupedia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calcupedia.io/
- group: commercial
  href: https://artifacts.apis.io/calcupedia-io/terms/calcupedia-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calcupedia-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calcupedia-io/privacy/calcupedia-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calcupedia-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calcupedia-io/eligibility/calcupedia-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calcupedia-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/calcupedia-io/data-license/calcupedia-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calcupedia-io-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: The provider's documentation site does not expose an OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract despite public docs.
  evidence:
  - status: 406
    url: https://calcupedia.io/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Calcupedia provides an extensive library of over 2,400 free calculators and converters that can be embedded on any website with a single line of code. The platform offers fully branded, customizable widgets without requiring developer effort, and includes AI-powered tools to create custom calculators. It serves businesses and developers looking to add interactive calculation functionality quickly and easily.
image: https://calcupedia.io/og/pages/home.png
layout: provider
modified: '2026-11-03'
name: Calcupedia
nav: Providers
network: true
overview: 'Calcupedia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calculators, Embeddings, No-Code, Lead Generation, and Finance.


  Calcupedia''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Calcupedia Plans Pricing
  plan_count: 4
  slug: calcupedia-io-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calcupedia-io/calcupedia-io-2026-12-08T195205.png
security:
- kind: domain-security
  name: Calcupedia Domain Security
  slug: calcupedia-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calcupedia-io
tags:
- Calculators
- Embeddings
- No-Code
- Lead Generation
- Finance
- Health
- Business
- AI Builder
website: https://calcupedia.io/
---
