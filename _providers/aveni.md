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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://aveni.ai/feed/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aveni.ai/
- group: agent
  href: https://artifacts.apis.io/aveni/llms/aveni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aveni-llms.txt
- group: agent
  href: https://artifacts.apis.io/aveni/well-known/aveni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aveni-well-known.yml
- group: other
  href: https://artifacts.apis.io/aveni/hosts/aveni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aveni-hosts.yml
- group: other
  href: https://artifacts.apis.io/aveni/vendors/aveni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aveni-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aveni.ai/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.aveni.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aveni.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://aveni.ai/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.aveni.ai/
- group: auth
  href: https://artifacts.apis.io/aveni/security/aveni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aveni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aveni/security/aveni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aveni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aveni.ai
- group: commercial
  href: https://artifacts.apis.io/aveni/terms/aveni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aveni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aveni/privacy/aveni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aveni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aveni/compliance/aveni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aveni-compliance.yml
- group: other
  href: https://artifacts.apis.io/aveni/eligibility/aveni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aveni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aveni/ai-preferences/aveni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aveni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aveni/data-license/aveni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aveni-data-license.yml
coverage:
  checked: 2026-09-26
  detail: The help.aveni.ai help page renders via JavaScript and no machine‑readable OpenAPI spec was found despite probing common spec endpoints.
  evidence:
  - status: 200
    url: https://help.aveni.ai/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Aveni is an award‑winning FinTech and RegTech company based in Edinburgh, United Kingdom. It provides AI‑powered solutions for financial services, automating compliance, risk management, client interactions and workflow efficiency. Its FinLLM technology and domain‑specific AI help banks, advisers and wealth managers ensure regulatory compliance while improving productivity. Trusted by major UK financial institutions, Aveni combines natural language processing with enterprise‑grade AI to deliver real‑time risk monitoring and automated case reviews.
image: https://aveni.ai/wp-content/uploads/2025/07/Aveni-1024x584.png
layout: provider
modified: '2026-10-06'
name: Aveni
nav: Providers
network: true
overview: 'Aveni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, RegTech, Artificial Intelligence, Financial Services, and Edinburgh.


  Aveni''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aveni/aveni-2026-10-11T101119.png
security:
- kind: domain-security
  name: Aveni Domain Security
  slug: aveni-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Aveni Trust Center
  slug: aveni-trust-center
  summary_line: ISO 27001
slug: aveni
tags:
- Fintech
- RegTech
- Artificial Intelligence
- Financial Services
- Edinburgh
website: https://aveni.ai
---
