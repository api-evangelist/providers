---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/hawthorne-health/conformance/hawthorne-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hawthorne-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hawthorne-health/llms/hawthorne-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hawthorne-health-llms.txt
- group: other
  href: https://artifacts.apis.io/hawthorne-health/hosts/hawthorne-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hawthorne-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/hawthorne-health/integrations/hawthorne-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hawthorne-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hawthorne-health/vendors/hawthorne-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hawthorne-health-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://hawthornehealth.com/research/get-started
- group: auth
  href: https://artifacts.apis.io/hawthorne-health/security/hawthorne-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawthorne-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hawthornehealth.com/
- group: company
  title: ''
  type: About
  url: https://hawthornehealth.com/about
- group: other
  title: ''
  type: Leadership
  url: https://hawthornehealth.com/about/leadership
- group: company
  title: ''
  type: Newsroom
  url: https://hawthornehealth.com/news
- group: other
  title: ''
  type: Resources
  url: https://hawthornehealth.com/resources
- group: operate
  title: ''
  type: FAQ
  url: https://hawthornehealth.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://hawthornehealth.com/contact
- group: company
  title: ''
  type: Careers
  url: https://hawthornehealth.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hawthornehealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hawthornehealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hawthornehealth
created: '2026-12-16'
description: Hawthorne Health, Inc. runs decentralized and community-based clinical trials, placing study visits in independent pharmacies and community clinics patients already trust, and in patients' homes through nurse-delivered at-home visits across the United States. Sponsors and CROs contract community sites, at-home visits and hybrid trial delivery under one operational structure and quality system, aiming to reach patient populations traditional research sites miss. Backed by SignalFire. No public developer API, documentation or API reference is published on its site.
image: https://hawthornehealth.com/open-graph.png
layout: provider
modified: '2026-12-16'
name: Hawthorne Health
nav: Providers
network: true
overview: 'Hawthorne Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Decentralized Trials, and Life Sciences.


  Hawthorne Health''s developer surface includes getting-started guide, FAQ, and 16 more developer resources.'
plans:
- name: Hawthorne Health Plans Pricing
  plan_count: 0
  slug: hawthorne-health-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.8
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hawthorne Health Domain Security
  slug: hawthorne-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hawthorne-health
tags:
- Company
- Healthcare
- Clinical Trials
- Decentralized Trials
- Life Sciences
- Pharmacy
- Patient Recruitment
website: https://hawthornehealth.com/
---
