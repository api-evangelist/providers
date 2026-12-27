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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://carbidesecure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://carbidesecure.com/product/subscription-plans/
- group: start
  title: ''
  type: SignUp
  url: https://carbidesecure.com/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carbidesecure.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbidesecure.com/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://carbidesecure.com/resources/category/blog-posts/
- group: operate
  title: ''
  type: Support
  url: https://carbidesecure.com/company/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbidesecure
- group: auth
  title: ''
  type: Compliance
  url: https://carbidesecure.com/company/trust-center/
- group: design
  href: https://artifacts.apis.io/carbide/conformance/carbide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbide-conformance.yml
- group: auth
  href: https://artifacts.apis.io/carbide/security/carbide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbide-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carbide/terms/carbide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbide/privacy/carbide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbide-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/carbide/data-license/carbide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carbide-data-license.yml
created: '2026-07-17'
description: Carbide (carbidesecure.com) is a compliance-automation and risk-management platform that pairs software with credentialed security advisors to help fast-growing organizations achieve and maintain security certifications and regulatory compliance. The platform automates evidence collection, maps controls across frameworks, tracks remediation tasks, surfaces compliance gaps, and continuously monitors cloud and business-tool integrations. Carbide supports SOC 2, ISO 27001, HIPAA, CMMC, CPCSC, GDPR, CCPA, NIST 800-53, NIST 800-171, PCI DSS, PIPEDA, and custom frameworks, and offers penetration testing and a customer-facing Trust Center product. Carbide is a Techstars portfolio company.
image: https://carbidesecure.com/wp-content/uploads/2022/04/LinkedIn-Link-Image.png
layout: provider
modified: '2026-07-18'
name: Carbide
nav: Providers
network: true
overview: 'Carbide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Security, Risk Management, and Governance.


  Carbide''s developer surface includes pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 20.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbide/carbide-2026-07-25T204500.png
security:
- kind: domain-security
  name: Carbide Domain Security
  slug: carbide-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carbide
tags:
- Company
- Compliance
- Security
- Risk Management
- Governance
- SOC 2
- ISO 27001
- Audit
- Compliance Automation
website: https://carbidesecure.com/
---
