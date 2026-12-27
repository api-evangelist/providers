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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.onthos.com/security-policy
- group: auth
  href: https://artifacts.apis.io/onthos/well-known/onthos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onthos-security.txt
- group: agent
  href: https://artifacts.apis.io/onthos/well-known/onthos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onthos-well-known.yml
- group: other
  href: https://artifacts.apis.io/onthos/hosts/onthos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onthos-hosts.yml
- group: other
  href: https://artifacts.apis.io/onthos/vendors/onthos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onthos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onthos/security/onthos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onthos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onthos/security/onthos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onthos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onthos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.onthos.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onthos.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onthos.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/onthos/terms/onthos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onthos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onthos/privacy/onthos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onthos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onthos/eligibility/onthos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onthos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onthos/ai-preferences/onthos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onthos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onthos/data-license/onthos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onthos-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI or other machine‑readable contract was found on the provider’s API host.
  evidence:
  - status: 0
    url: https://api.onthos.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Onthos provides intelligence products and ontology infrastructure for financial markets. It builds a dynamic ontology layer that maps global companies, industry classifications, thematic factor models, and concept-to-universe frameworks. Their solutions enable clients such as asset managers, ETFs, investment banks, hedge funds, and wealth platforms to transform raw information into connected knowledge for applications and AI agents. Onthos also offers a platform for building custom ontologies and delivering market insights through APIs and data services.
image: https://www.onthos.com/preview.png
layout: provider
modified: '2026-10-29'
name: Onthos
nav: Providers
network: true
overview: 'Onthos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Ontology, Data, and Intelligence.


  Onthos'' developer surface includes engineering blog and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onthos/onthos-2026-11-03T140610.png
security:
- kind: domain-security
  name: Onthos Domain Security
  slug: onthos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onthos Vulnerability Disclosure
  slug: onthos-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onthos
tags:
- Company
- Finance
- Ontology
- Data
- Intelligence
website: https://www.onthos.com/
---
