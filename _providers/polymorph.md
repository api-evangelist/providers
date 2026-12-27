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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://usepolymorph.com/
- group: company
  title: ''
  type: CrunchBase
  url: https://www.crunchbase.com/organization/polymorph-0146
- group: other
  title: ''
  type: Y Combinator
  url: https://www.ycombinator.com/companies/polymorph
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usepolymorph.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usepolymorph.com/legal/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://usepolymorph.com/legal
- group: operate
  title: ''
  type: Support
  url: mailto:founders@usepolymorph.com
- group: auth
  href: https://artifacts.apis.io/polymorph/security/polymorph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polymorph-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://usepolymorph.com/legal/security
- group: auth
  href: https://artifacts.apis.io/polymorph/security/polymorph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polymorph-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/polymorph/terms/polymorph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polymorph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polymorph/privacy/polymorph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polymorph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polymorph/eligibility/polymorph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polymorph-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/polymorph/data-license/polymorph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polymorph-data-license.yml
created: '2026-07-17'
description: Polymorph is a Y Combinator (Winter 2026) startup building adaptive consumer internet infrastructure that personalizes user experiences with AI agents. Founded in San Francisco by Andrew Sy, the platform runs thousands of continuous product and lifecycle-engagement experiments for its customers, each carrying the craft of that product's direction and brand, so consumer teams can scale experimentation in product surfaces without being bottlenecked by headcount or design capacity. Its stated vision is to make the consumer internet polymorphic — one that adapts to each user and optimizes for delightful experiences. As of this profile the company operates a marketing site only; it publishes no public API, developer documentation, SDKs, or developer portal.
image: https://usepolymorph.com/polymorph-mark.png
layout: provider
modified: '2026-07-20'
name: Polymorph
nav: Providers
network: true
overview: 'Polymorph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personalization, Experimentation, Consumer Internet, and Artificial Intelligence.


  Polymorph''s developer surface includes legal docs, support, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 13.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 9.5
  previous_composite: 14.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polymorph/polymorph-2026-09-02T151711.png
security:
- kind: domain-security
  name: Polymorph Domain Security
  slug: polymorph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Polymorph Vulnerability Disclosure
  slug: polymorph-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: polymorph
tags:
- Company
- Personalization
- Experimentation
- Consumer Internet
- Artificial Intelligence
- Machine Learning
- Growth
- Y Combinator
website: https://usepolymorph.com/
---
