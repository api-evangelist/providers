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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The ACM Digital Library search endpoint allows programmatic querying of computing literature across ACM's full publication corpus. Queries are issued against the doSearch action endpoint with paramete
  name: ACM Digital Library Search API
  slug: acm-search-api
- description: Individual publications, conference papers, and journal articles in the ACM Digital Library are accessible via persistent DOI-based URLs at dl.acm.org/doi/{doi}. ACM maintains DOI registration through
  name: ACM Digital Library Content Retrieval API
  slug: acm-content-retrieval-api
- description: The ACM Digital Library provides citation export functionality supporting BibTeX, EndNote, and ACM Reference format downloads for individual articles and bulk search result sets. Users can export indi
  name: ACM Digital Library Citation Export API
  slug: acm-citation-export-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/acm/plans/acm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acm/rate-limits/acm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acm/finops/acm-finops.yml
  title: ''
  type: FinOps
  url: finops/acm-finops.yml
- group: auth
  href: https://artifacts.apis.io/acm/security/acm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acm/security/acm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dl.acm.org/
- group: docs
  title: ''
  type: Documentation
  url: https://libraries.acm.org/digital-library/platform-and-features
- group: auth
  title: ''
  type: Authentication
  url: https://libraries.acm.org/subscriptions-access/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://libraries.acm.org/subscriptions-access
- group: commercial
  title: ''
  type: CorporatePricing
  url: https://libraries.acm.org/subscriptions-access/corporate-pricing
- group: commercial
  title: ''
  type: GovernmentPricing
  url: https://libraries.acm.org/subscriptions-access/government/dl-pricing
- group: commercial
  title: ''
  type: AcademicPricing
  url: https://libraries.acm.org/subscriptions-access/academic/dl-pricing
- group: other
  title: ''
  type: OpenAccess
  url: https://dl.acm.org/openaccess
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acm.org/publications/policies/copyright-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acm.org/about-acm/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://cacm.acm.org/
- group: learn
  title: ''
  type: TrainingResources
  url: https://libraries.acm.org/training-resources
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/association-for-computing-machinery
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TheOfficialACM
- group: operate
  title: ''
  type: Support
  url: https://dl.acm.org/contact
- group: commercial
  href: https://artifacts.apis.io/acm/terms/acm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acm/privacy/acm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acm/eligibility/acm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acm/ai-preferences/acm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acm/data-license/acm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acm-data-license.yml
created: '2026-06-13'
description: The ACM Digital Library is the world's most comprehensive collection of full-text articles and bibliographic literature covering computing and information technology. Published by the Association for Computing Machinery (ACM), it provides access to journals, conference proceedings, magazines, newsletters, and technical reports spanning the complete history of ACM publications. As of January 2026, the ACM Digital Library is fully open access, offering free basic access to its entire corpus of computing research. Programmatic access is available through web-based search endpoints, DOI-based content retrieval, citation export (BibTeX, EndNoteL, ACM Ref), and Premium tier bulk download and research analytics capabilities. The library also provides the ACM Guide to Computing Literature, a comprehensive bibliographic database extending beyond ACM publications to cover the broader computing literature.
finops:
- has_sources: false
  method: generated
  name: ACM Digital Library Finops
  primary_unit: ''
  service_category: API
  slug: acm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acm.png
layout: provider
modified: '2026-06-13'
name: ACM Digital Library
nav: Providers
network: true
overview: 'ACM Digital Library is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Academic, Bibliographic Records, Citations, Computing, and Conference Proceedings.


  ACM Digital Library''s developer surface includes documentation, authentication, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: ACM Digital Library Plans Pricing
  plan_count: 2
  slug: acm-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: ACM Digital Library Rate Limits
  slug: acm-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 18.4
      score: 26.3
      weight: 0.15
    base: 22.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 16.7
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acm/acm-2026-06-20T171406.png
security:
- kind: domain-security
  name: ACM Digital Library Domain Security
  slug: acm-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ACM Digital Library Vulnerability Disclosure
  slug: acm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: acm
tags:
- Academic
- Bibliographic Records
- Citations
- Computing
- Conference Proceedings
- DOI
- Digital Library
- Journals
- Metadata
- Open Access
- Publications
- Research
- Scholarly
website: https://dl.acm.org/
---
