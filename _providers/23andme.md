---
access_model:
  confidence: medium
  label: Partner Only
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.23andme.org/partners/marketplace/
  - https://api.23andme.com/dev/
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.23andme.org/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.23andme.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/23andMe
- group: company
  title: ''
  type: Blog
  url: https://www.23andme.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://customercare.23andme.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.23andme.org/shop/compare-dna-tests/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.23andme.org/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.23andme.org/legal/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/23andme/security/23andme-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/23andme-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.23andme.org/trust-center/
- group: auth
  href: https://artifacts.apis.io/23andme/security/23andme-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/23andme-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/23andme_bbp?type=team
- group: auth
  href: https://artifacts.apis.io/23andme/security/23andme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/23andme-domain-security.yml
- group: design
  href: https://artifacts.apis.io/23andme/conformance/23andme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/23andme-conformance.yml
- group: design
  href: https://artifacts.apis.io/23andme/lifecycle/23andme-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/23andme-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/23andme/llms/23andme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/23andme-llms.txt
- group: build
  href: https://artifacts.apis.io/23andme/packages/23andme-packages.yml
  title: ''
  type: Packages
  url: packages/23andme-packages.yml
- group: commercial
  href: https://artifacts.apis.io/23andme/plans/23andme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/23andme-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/23andme/rate-limits/23andme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/23andme-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/23andme/terms/23andme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/23andme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/23andme/privacy/23andme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/23andme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/23andme/compliance/23andme-compliance.yml
  title: ''
  type: Attestations
  url: compliance/23andme-compliance.yml
- group: other
  href: https://artifacts.apis.io/23andme/eligibility/23andme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/23andme-eligibility.yml
created: '2026-07-17'
description: 23andMe is a consumer genetics company founded in 2006 that sells saliva-based DNA test kits and returns ancestry composition across 4,500+ regions, DNA relative matching, FDA-cleared genetic health predisposition and carrier-status reports, pharmacogenetics, polygenic risk scores, wellness and trait insights, plus a Total Health tier adding exome sequencing, biannual blood testing and genetics-informed telehealth. It is now operated by the 23andMe Research Institute, a non-profit, following the company's 2025 Chapter 11 bankruptcy; the canonical consumer domain migrated from 23andme.com to 23andme.org, which serves the company's llms.txt, trust center and shop. 23andMe published a scope-gated OAuth 2.0 Personal Genome API at api.23andme.com but closed general third-party developer access in September 2018. It still markets API and raw-data integration through the 23andMe Marketplace as a partner arrangement, though no machine-readable contract, API reference, pricing or rate
  limits are published publicly, and the developer portal host answers a Cloudflare bot challenge to anonymous requests.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/23andme.png
layout: provider
modified: '2026-10-06'
name: 23andMe
nav: Providers
network: true
overview: '23andMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Genetics, Genomics, and DNA Testing.


  23andMe''s developer surface includes engineering blog, support, pricing, and 20 more developer resources.'
plans:
- name: 23andMe Plans Pricing
  plan_count: 4
  slug: 23andme-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: 23andMe Rate Limits
  slug: 23andme-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 25.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 27.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/23andme/23andme-2026-10-11T134420.png
security:
- kind: domain-security
  name: 23andMe Domain Security
  slug: 23andme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 23andMe Vulnerability Disclosure
  slug: 23andme-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: 23andMe Trust Center
  slug: 23andme-trust-center
  summary_line: HIPAA Compliance, ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 27018, Genetic Information Nondiscrimination Act (GINA), General Data Protection Regulation (GDPR), State Consumer Privacy & Health Privacy Laws (U.S.), FDA Authorization, Common Rule
slug: 23andme
tags:
- Company
- Health Tech
- Genetics
- Genomics
- DNA Testing
- Ancestry
- Consumer Health
- Bioinformatics
- Precision Medicine
- Pharmacogenomics
- Telehealth
- Health Research
website: https://www.23andme.org/
---
