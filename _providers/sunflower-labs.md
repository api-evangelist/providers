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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/sunflower-labs/changelog/sunflower-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sunflower-labs-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sunflower-labs.com/
- group: design
  href: https://artifacts.apis.io/sunflower-labs/conformance/sunflower-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunflower-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunflower-labs/llms/sunflower-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunflower-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/sunflower-labs/well-known/sunflower-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunflower-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunflower-labs/hosts/sunflower-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunflower-labs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunflower-labs.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sunflower-labs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunflower-labs.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sunflower-labs.com/news
- group: start
  title: ''
  type: Login
  url: https://sunflower-labs.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://sunflower-labs.com/release-notes
- group: auth
  href: https://artifacts.apis.io/sunflower-labs/security/sunflower-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sunflower-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sunflower-labs/security/sunflower-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunflower-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunflower-labs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sunflower-labs.com/specs
- group: operate
  title: ''
  type: Support
  url: https://sunflower-labs.com/contact
- group: commercial
  href: https://artifacts.apis.io/sunflower-labs/terms/sunflower-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunflower-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunflower-labs/privacy/sunflower-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunflower-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sunflower-labs/eligibility/sunflower-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sunflower-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sunflower-labs/data-license/sunflower-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sunflower-labs-data-license.yml
created: '2026-10-23'
description: Sunflower Labs is an innovative technology company focused on developing advanced AI-driven solutions for agricultural optimization. Founded with the mission to empower farmers through data-driven insights, Sunflower Labs offers a suite of APIs that provide real-time environmental monitoring, crop health analytics, and predictive yield modeling. Backed by leading venture capital firms including Sequoia Capital, the company leverages cutting‑edge machine learning and IoT sensor integration to deliver actionable recommendations that improve sustainability, increase productivity, and reduce resource waste across the agricultural sector. Their platform integrates seamlessly with existing farm management systems, offering developers robust documentation, SDKs, and support to build custom applications that drive the future of smart farming.
image: https://framerusercontent.com/images/pwziuWTwQF0SJfWWKvegVdkbCA.png
layout: provider
modified: '2026-10-23'
name: Sunflower Labs
nav: Providers
network: true
overview: 'Sunflower Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agriculture, IoT, and Data Analytics.


  Sunflower Labs'' developer surface includes changelog, documentation, support, and 18 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunflower-labs/sunflower-labs-2026-11-03T144017.png
security:
- kind: domain-security
  name: Sunflower Labs Domain Security
  slug: sunflower-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sunflower Labs Trust Center
  slug: sunflower-labs-trust-center
  summary_line: ISO 27001, GDPR
slug: sunflower-labs
tags:
- Company
- Artificial Intelligence
- Agriculture
- IoT
- Data Analytics
- Venture Capital
website: https://sunflower-labs.com/
---
