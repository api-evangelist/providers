---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/skusafe/llms/skusafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skusafe-llms.txt
- group: other
  href: https://artifacts.apis.io/skusafe/hosts/skusafe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skusafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/skusafe/vendors/skusafe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skusafe-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.skusafe.com
- group: auth
  title: ''
  type: Security
  url: https://skusafe.com/legal/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SKUsafe
- group: auth
  href: https://artifacts.apis.io/skusafe/security/skusafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skusafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skusafe.com/
- group: company
  title: ''
  type: Blog
  url: https://skusafe.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://skusafe.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skusafe.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skusafe.com/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.skusafe.com/
- group: commercial
  href: https://artifacts.apis.io/skusafe/terms/skusafe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skusafe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skusafe/privacy/skusafe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skusafe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skusafe/compliance/skusafe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/skusafe-compliance.yml
- group: other
  href: https://artifacts.apis.io/skusafe/eligibility/skusafe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skusafe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skusafe/ai-preferences/skusafe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skusafe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skusafe/data-license/skusafe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skusafe-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The developer portal at https://app.skusafe.com/ requires login, preventing access to API documentation or contracts.
  evidence:
  - status: 200
    url: https://app.skusafe.com/
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: SKUSafe provides AI‑native product lifecycle management (PLM) software tailored for the food, beverage, and supplement industries. The platform unifies specifications, formulations, labeling, approvals, and audit trails in a single system, enabling R&D, quality, and supply‑chain teams to collaborate efficiently. Features include digital sign‑off, multi‑geo label generation, lot traceability, purchase‑order management, and automated compliance reporting. SKUSafe helps companies accelerate product development while maintaining regulatory compliance and improving supply‑chain visibility.
image: https://skusafe.com/assets/skusafe-logo.svg
layout: provider
modified: '2026-10-29'
name: SKUSafe
nav: Providers
network: true
overview: 'SKUSafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Beverages, Consumer Packaged Goods, and PLM.


  SKUSafe''s developer surface includes engineering blog, pricing, and 17 more developer resources.'
plans:
- name: SKUSafe Plans Pricing
  plan_count: 0
  slug: skusafe-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: SKUSafe Rate Limits
  slug: skusafe-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 29
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/skusafe/skusafe-2026-11-03T143314.png
security:
- kind: authentication
  name: SKUSafe Authentication
  slug: skusafe-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SKUSafe Domain Security
  slug: skusafe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skusafe
tags:
- Company
- Food
- Beverages
- Consumer Packaged Goods
- PLM
- Supply Chain
- Quality Management
website: https://www.skusafe.com/
---
