---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
api_count: 1
apis:
- description: CyberConnect is CyberCube's API layer for integrating its cyber risk models, analytics and signals into a customer's own systems. CyberCube advertises API capabilities across catastrophe risk manageme
  name: CyberConnect
  slug: cyberconnect
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cybcube.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.cybcube.com/
- group: start
  title: ''
  type: Login
  url: https://login.cybcube.com/
- group: operate
  title: ''
  type: Support
  url: https://www.cybcube.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cybcube.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cybcube.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.cybcube.com/news/2020/07/cybercube-completes-soc-2-type-ii-certification-demonstrating-level-of-customer-data-security
- group: design
  href: https://artifacts.apis.io/cybercube/conformance/cybercube-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cybercube-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cybercube/security/cybercube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybercube-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cybercube/llms/cybercube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybercube-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cybercube/plans/cybercube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cybercube-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cybercube/rate-limits/cybercube-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cybercube-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cybercube/terms/cybercube-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybercube-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybercube/privacy/cybercube-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybercube-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cybercube/compliance/cybercube-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cybercube-compliance.yml
- group: other
  href: https://artifacts.apis.io/cybercube/eligibility/cybercube-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cybercube-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cybercube/ai-preferences/cybercube-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cybercube-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cybercube/data-license/cybercube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cybercube-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: CyberCube's Atlas documentation portal ships a SwaggerUI/apidom OpenAPI renderer in its JS bundle but serves every anonymous request the same 2,259-byte login shell, and the production API host api.cybcube.com answers unauthenticated calls with an AWS API Gateway MissingAuthenticationTokenException — the specification exists, only its distribution is closed.
  evidence:
  - status: 403
    url: https://api.cybcube.com/openapi.json
  - status: 200
    url: https://docs.atlas.cybcube.com/openapi.json
  - status: 403
    url: https://api.docs.atlas.cybcube.com/
  - status: 404
    url: https://www.cybcube.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-11'
description: CyberCube is a cyber risk analytics provider for the insurance industry — brokers, insurers, reinsurers and cyber ILS investors — translating cyber risk into quantified financial impact. Its product line spans Account Manager (single-risk underwriting), Portfolio Manager (portfolio aggregation and catastrophe loss modeling), Broking Manager, Exposure Manager, SPoF Intelligence (digital supply-chain single points of failure) and the Industry Exposure Databases. CyberConnect is the company's API layer, marketed as a way to deliver CyberCube models, insights and signals into a customer's own underwriting, exposure-management and capital-modeling workflows, spanning catastrophe risk management, risk scoring, financial loss modeling, reinsurance modeling, SPoF intelligence, risk intelligence and threat modeling. The CyberConnect reference and the Atlas documentation portal sit behind a customer login, and the production API host answers unauthenticated requests with an AWS API Gateway
  authentication challenge.
image: https://www.cybcube.com/hubfs/cybercube-logo-white.svg
layout: provider
modified: '2026-10-06'
name: CyberCube
nav: Providers
network: true
overview: 'CyberCube is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cyber Risk, Insurance, Analytics, and Risk Modeling.


  CyberCube''s developer surface includes support and 17 more developer resources.'
plans:
- name: CyberCube Plans Pricing
  plan_count: 0
  slug: cybercube-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: CyberCube Rate Limits
  slug: cybercube-rate-limits
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybercube/cybercube-2026-09-02T145213.png
security:
- kind: domain-security
  name: CyberCube Domain Security
  slug: cybercube-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cybercube
tags:
- Company
- Cyber Risk
- Insurance
- Analytics
- Risk Modeling
- Cybersecurity
- Reinsurance
- Catastrophe Modeling
- Underwriting
- Insurtech
website: https://www.cybcube.com/
---
