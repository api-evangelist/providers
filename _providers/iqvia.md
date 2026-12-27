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
    agent_skills: documented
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
    openapi_examples: documented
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides pricing and market access data and analytics.
  name: IQVIA Pricing & Market Access API
  slug: iqvia-pricing-market-access-api
- description: 'SOAP API (Napier service) for the Nexxus Marketing pharmaceutical commercial marketing platform, inherited from the Appature acquisition: get, create, update, upsert, match, merge, describe and delete'
  name: IQVIA Nexxus Marketing API (retired)
  slug: iqvia-nexxus-marketing-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/iqvia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iqvia.com/solutions/commercialization/commercial-analytics/pricing-and-market-access
- group: other
  href: https://artifacts.apis.io/iqvia/hosts/iqvia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iqvia-hosts.yml
- group: build
  href: https://artifacts.apis.io/iqvia/integrations/iqvia-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/iqvia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/iqvia/vendors/iqvia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iqvia-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.iqvia.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.iqvia.com/about-us/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.iqvia.com/newsroom
- group: auth
  href: https://artifacts.apis.io/iqvia/security/iqvia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqvia-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IQVIA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iqvia
- group: company
  title: ''
  type: Website
  url: https://www.iqvia.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quintilesims
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iqvia.com/about-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iqvia.com/about-us/privacy
- group: start
  title: ''
  type: Login
  url: https://login.customerportal.iqvia.com/
- group: operate
  title: ''
  type: Support
  url: https://www.iqvia.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/iqvia/terms/iqvia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iqvia-terms-of-service.yml
coverage:
  checked: '2026-12-02'
  detail: The only commercial-management API IQVIA ever documented publicly, the Nexxus Marketing SOAP API, is retired (api.appatureinc.com and nexxusdocs.imshealth.com no longer resolve) and developer.iqvia.com 302-redirects to deviq.iqvia.com, which does not resolve publicly, leaving only the customer portal login.
  evidence:
  - status: 302
    url: https://developer.iqvia.com
  - status: 200
    url: https://login.customerportal.iqvia.com/
  - status: 200
    url: https://github.com/quintilesims/NexxusMarketingAPI2Samples
  - status: 0
    url: https://api.appatureinc.com/
  reason: customer-only-docs
  state: gated
created: '2026-03-21'
description: 'IQVIA empowers life sciences organizations to accelerate innovation, improve patient outcomes, and bring treatments to market faster through advanced analytics and technology. IQVIA is a Fortune 500 company offering data, analytics, clinical research, and connected intelligence services. IQVIA publishes no public API reference: developer.iqvia.com redirects to deviq.iqvia.com, which does not resolve on the public internet.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iqvia.png
layout: provider
modified: '2026-12-02'
name: IQVIA
nav: Providers
network: true
overview: 'IQVIA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Clinical Research, Fortune 500, Healthcare, and Life Sciences.


  IQVIA''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 21.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 22.6
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 20.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iqvia/iqvia-2026-06-20T183608.png
security:
- kind: domain-security
  name: IQVIA Domain Security
  slug: iqvia-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: iqvia
tags:
- Analytics
- Clinical Research
- Fortune 500
- Healthcare
- Life Sciences
- Clinical Trials
- Pharmaceuticals
- Biotechnology
website: https://www.iqvia.com
---
