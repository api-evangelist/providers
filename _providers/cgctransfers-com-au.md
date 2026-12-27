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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 11.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CGC Airport Transfers Agentic Access
  operation_count: 2
  slug: cgctransfers-com-au-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public read endpoints for quotes and routes.
  name: CGC Airport Transfers Public API
  slug: cgc-airport-transfers-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/cgctransfers-com-au/agentic-access/cgctransfers-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cgctransfers-com-au-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cgctransfers-com-au/rules/cgctransfers-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/cgctransfers-com-au-rules.yml
- group: auth
  href: https://artifacts.apis.io/cgctransfers-com-au/security/cgctransfers-com-au-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cgctransfers-com-au-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cgctransfers-com-au/conformance/cgctransfers-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cgctransfers-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cgctransfers-com-au/llms/cgctransfers-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cgctransfers-com-au-llms.txt
- group: other
  href: https://artifacts.apis.io/cgctransfers-com-au/a2a/cgctransfers-com-au-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cgctransfers-com-au-a2a.yml
- group: auth
  href: https://artifacts.apis.io/cgctransfers-com-au/well-known/cgctransfers-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cgctransfers-com-au-security.txt
- group: agent
  href: https://artifacts.apis.io/cgctransfers-com-au/well-known/cgctransfers-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cgctransfers-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/cgctransfers-com-au/hosts/cgctransfers-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cgctransfers-com-au-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cgctransfers-com-au/security/cgctransfers-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cgctransfers-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cgctransfers-com-au/security/cgctransfers-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cgctransfers-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cgctransfers.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cgctransfers.com.au/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cgctransfers.com.au/bookingtermsandconditions/
- group: commercial
  href: https://artifacts.apis.io/cgctransfers-com-au/terms/cgctransfers-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cgctransfers-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cgctransfers-com-au/privacy/cgctransfers-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cgctransfers-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cgctransfers-com-au/eligibility/cgctransfers-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cgctransfers-com-au-eligibility.yml
created: '2026-11-03'
description: CGC Airport Transfers provides private, pre‑booked airport transfer services on the Gold Coast and Brisbane. Customers can book fixed‑price rides from $55 for sedans or $85 for Kia Carnivals, with GST and tolls included. The service covers Gold Coast Airport (OOL), Brisbane Airport (BNE), Byron Bay and Northern NSW, offering door‑to‑door transport, in‑terminal meet‑and‑greet, 24/7 reservations via SMS or WhatsApp, and child‑seat options. Operating since 2020, the company holds a Queensland Booked Hire Service Licence and complies with Australian tax regulations, retaining records for five years.
image: https://cgctransfers.com.au/wp-content/uploads/2026/10/cgc-kia-carnival-black-1024x512.webp
layout: provider
modified: '2026-11-03'
name: CGC Airport Transfers
nav: Providers
network: true
overview: 'CGC Airport Transfers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Airport Transfers, Private Transport, Australia, Gold Coast, and Brisbane.


  The CGC Airport Transfers catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: CGC Airport Transfers API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: cgctransfers-com-au-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cgctransfers-com-au/cgctransfers-com-au-2026-12-08T195749.png
security:
- kind: domain-security
  name: CGC Airport Transfers Domain Security
  slug: cgctransfers-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CGC Airport Transfers Vulnerability Disclosure
  slug: cgctransfers-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cgctransfers-com-au
tags:
- Airport Transfers
- Private Transport
- Australia
- Gold Coast
- Brisbane
website: https://cgctransfers.com.au/
---
