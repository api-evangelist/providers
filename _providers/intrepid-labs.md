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
api_count: 1
apis:
- description: API documentation not publicly available; platform details are described on the website.
  name: Intrepid Labs API
  slug: intrepid-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/intrepid-labs/hosts/intrepid-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intrepid-labs-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.intrepidlabs.tech/
- group: company
  title: ''
  type: Newsroom
  url: https://www.intrepidlabs.tech/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.intrepidlabs.tech/articles/getting-started
- group: auth
  href: https://artifacts.apis.io/intrepid-labs/security/intrepid-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intrepid-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intrepidlabs.tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intrepidlabs.tech/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intrepidlabs.tech/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.intrepidlabs.tech/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intrepid-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intrepidlabs.tech/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intrepidlabs.tech/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.intrepidlabs.tech/contact-us
- group: commercial
  href: https://artifacts.apis.io/intrepid-labs/terms/intrepid-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intrepid-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intrepid-labs/privacy/intrepid-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intrepid-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intrepid-labs/eligibility/intrepid-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intrepid-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intrepid-labs/data-license/intrepid-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intrepid-labs-data-license.yml
coverage:
  detail: Platform page renders via Framer with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.intrepidlabs.tech/platform
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Intrepid Labs is an AI‑driven drug formulation platform that accelerates therapeutic development by combining artificial intelligence, automation, and deep pharmaceutical expertise. The company’s mission is to make drug development faster, more predictive, and patient‑centered, offering capabilities such as molecule selection, AI‑guided formulation design, and manufacturable formulation delivery for pharma partners worldwide.
image: https://framerusercontent.com/images/oLzype3QKbRgjcVBvMm2zUp5090.png
layout: provider
modified: '2026-10-29'
name: Intrepid Labs
nav: Providers
network: true
overview: 'Intrepid Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug-Formulation, Pharma, and Platform.


  Intrepid Labs'' developer surface includes getting-started guide and 16 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intrepid-labs/intrepid-labs-2026-11-03T134007.png
security:
- kind: domain-security
  name: Intrepid Labs Domain Security
  slug: intrepid-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: intrepid-labs
tags:
- Company
- Artificial Intelligence
- Drug-Formulation
- Pharma
- Platform
- Startups
website: https://www.intrepidlabs.tech
---
