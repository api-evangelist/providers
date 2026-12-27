---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/asa24/plans/asa24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asa24-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://epi.grants.cancer.gov/asa24/respondent/confidentiality.html
- group: auth
  href: https://artifacts.apis.io/asa24/security/asa24-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asa24-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hhs.gov/vulnerability-disclosure-policy/index.html
- group: auth
  href: https://artifacts.apis.io/asa24/security/asa24-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/asa24-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/asa24/lifecycle/asa24-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asa24-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asa24/conformance/asa24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asa24-conformance.yml
- group: other
  href: https://artifacts.apis.io/asa24/hosts/asa24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asa24-hosts.yml
- group: auth
  href: https://artifacts.apis.io/asa24/security/asa24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asa24-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epi.grants.cancer.gov/asa24/
- group: docs
  title: ''
  type: Documentation
  url: https://epi.grants.cancer.gov/asa24/researcher/instructions.html
- group: start
  title: ''
  type: GettingStarted
  url: https://epi.grants.cancer.gov/asa24/register/
- group: start
  title: ''
  type: SignUp
  url: https://epi.grants.cancer.gov/asa24/register/
- group: operate
  title: ''
  type: Support
  url: https://epi.grants.cancer.gov/asa24/support/contact.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://epi.grants.cancer.gov/asa24/resources/faq.html
- group: commercial
  title: ''
  type: Pricing
  url: https://epi.grants.cancer.gov/asa24/respondent/costs.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cancer.gov/policies/privacy-security
- group: company
  title: ''
  type: Newsroom
  url: https://epi.grants.cancer.gov/news/
coverage:
  checked: '2026-10-30'
  detail: ASA24 is a browser application whose researchers download analysis files from a researcher website, and its pages document no API, spec or SDK; the only integration offered is a per-study single sign-on redirect set up at a nominal charge.
  evidence:
  - status: 200
    url: https://epi.grants.cancer.gov/asa24/respondent/costs.html
  - status: 200
    url: https://epi.grants.cancer.gov/asa24/resources/faq.html
  - status: 404
    url: https://epi.grants.cancer.gov/llms.txt
  reason: no-developer-program
  state: none
created: '2026-10-30'
description: ASA24, the Automated Self-Administered 24-Hour Dietary Assessment Tool, is a free web-based tool from the US National Cancer Institute (NCI) that collects 24-hour dietary recalls and food records. Researchers register studies and download analysis files through a researcher website; no public API is documented.
layout: provider
modified: '2026-10-30'
name: ASA24 (NCI)
nav: Providers
network: true
overview: 'ASA24 (NCI) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dietary Assessment, Nutrition, Public Health, and Research.


  ASA24 (NCI)''s developer surface includes documentation, getting-started guide, signup flow, support, pricing, and 13 more developer resources.'
plans:
- name: ASA24 (NCI) Plans Pricing
  plan_count: 2
  slug: asa24-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: ASA24 (NCI) Rate Limits
  slug: asa24-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.45
      facet: regulatory
      mean: 13.3
      score: 29.6
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asa24/asa24-2026-12-08T192911.png
security:
- kind: domain-security
  name: ASA24 (NCI) Domain Security
  slug: asa24-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ASA24 (NCI) Vulnerability Disclosure
  slug: asa24-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: ASA24 (NCI) Trust Center
  slug: asa24-trust-center
  summary_line: FISMA Moderate
slug: asa24
tags:
- Company
- Dietary Assessment
- Nutrition
- Public Health
- Research
- Government
website: https://epi.grants.cancer.gov/asa24/
---
