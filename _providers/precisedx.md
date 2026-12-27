---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/precisedx/plans/precisedx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precisedx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/precisedx/rate-limits/precisedx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/precisedx-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/precisedx/security/precisedx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precisedx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.precisedx.ai/
- group: start
  title: ''
  type: Login
  url: https://portal.precisedx.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.precisedx.ai/portal-signup
- group: operate
  title: ''
  type: Support
  url: https://www.precisedx.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.precisedx.ai/publications
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PreciseDx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.precisedx.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.precisedx.ai/terms-of-service
- group: auth
  title: ''
  type: Compliance
  url: https://www.precisedx.ai/certifications
- group: design
  href: https://artifacts.apis.io/precisedx/conformance/precisedx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precisedx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/precisedx/llms/precisedx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precisedx-llms.txt
- group: other
  href: https://artifacts.apis.io/precisedx/privacy/precisedx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/precisedx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/precisedx/compliance/precisedx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/precisedx-compliance.yml
coverage:
  checked: '2026-08-26'
  detail: PreciseDx is a CLIA-certified clinical laboratory whose product is an ordered breast cancer prognostic test, not software — clinicians order PreciseBreast through an email-and-password web portal at portal.precisedx.ai and no api., docs. or developer. subdomain resolves in DNS at all.
  evidence:
  - status: 200
    url: https://portal.precisedx.ai/
  - status: 404
    url: https://portal.precisedx.ai/openapi.json
  - status: 404
    url: https://www.precisedx.ai/openapi.json
  - status: 404
    url: https://www.precisedx.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.precisedx.ai/llms.txt
  - status: 200
    url: https://api.github.com/orgs/PreciseDx/repos
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: PreciseDx is a New York-based AI digital pathology and oncology diagnostics company, founded out of the digital pathology program at Mount Sinai Health System. Its OncoIntelligence platform applies a patented Morphology Feature Array to hematoxylin and eosin (H&E) stained tissue images, combining AI-derived morphology features with clinicopathologic factors to produce an OncoIntelligence Score. The flagship test, PreciseBreast, stratifies early-stage breast cancer patients into high- and low-risk cohorts for disease recurrence up to 8.8 years, clinically validated across more than 1,600 cases, returning results in hours rather than the two to six weeks required for gene expression testing and at roughly 30 percent of the cost. PreciseDx operates CLIA-certified and CAP-accredited laboratories in New York City and Miami and is licensed in all 50 states. Test ordering for clinicians is handled through an authenticated web portal; the company publishes no public developer program,
  API documentation, or machine-readable API contract.
image: https://cdn.prod.website-files.com/67378b4f7c5e7a479024673e/6744ba2778d8a8afb2c924d1_PreciseDx-Webclip.svg
layout: provider
modified: '2026-08-26'
name: PreciseDx
nav: Providers
network: true
overview: 'PreciseDx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and Digital Pathology.


  PreciseDx''s developer surface includes signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: PreciseDx Plans Pricing
  plan_count: 0
  slug: precisedx-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PreciseDx Rate Limits
  slug: precisedx-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/precisedx/precisedx-2026-09-02T151906.png
security:
- kind: domain-security
  name: PreciseDx Domain Security
  slug: precisedx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: precisedx
tags:
- Company
- Health
- Healthcare
- Diagnostics
- Digital Pathology
- Oncology
- Artificial Intelligence
- Machine Learning
- Clinical Laboratory
- Precision Medicine
website: https://www.precisedx.ai/
---
