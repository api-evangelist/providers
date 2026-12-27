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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/nucleo/vendors/nucleo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nucleo-vendors.yml
- group: design
  href: https://artifacts.apis.io/nucleo/conformance/nucleo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nucleo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nucleo/well-known/nucleo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nucleo-well-known.yml
- group: other
  href: https://artifacts.apis.io/nucleo/hosts/nucleo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nucleo-hosts.yml
- group: build
  href: https://artifacts.apis.io/nucleo/integrations/nucleo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nucleo-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.oneleet.com/articles/6680711870-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oneleet.com/
- group: auth
  href: https://artifacts.apis.io/nucleo/security/nucleo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nucleo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nucleo/security/nucleo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nucleo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nucleoresearch.com/
- group: company
  title: ''
  type: About
  url: https://nucleoresearch.com/about/
- group: other
  title: ''
  type: Products
  url: https://nucleoresearch.com/products/
- group: company
  title: ''
  type: Newsroom
  url: https://nucleoresearch.com/news/
- group: company
  title: ''
  type: Careers
  url: https://nucleoresearch.com/careers/
- group: auth
  title: ''
  type: Security
  url: https://nucleoresearch.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneleet.com/nucleo-research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nucleoresearch.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nucleoresearch.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/104346288
- group: other
  title: ''
  type: X
  url: https://x.com/nucleo_research
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/nucleo
created: '2026-12-23'
description: Nucleo (Nucleo Research Inc.), a Y Combinator-backed company, builds AI technology for medical imaging that turns routine CT and MRI scans into quantitative insights for researchers, hospitals and pharma teams. Its products automate body composition analysis (skeletal muscle and fat), lesion detection and tracking with a RECIST 1.1 workflow, and organ and fat measurements. No public developer API or documentation is published on its site.
image: https://nucleoresearch.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Nucleo
nav: Providers
network: true
overview: 'Nucleo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Artificial Intelligence, and Radiology.


  Nucleo''s developer surface includes getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Nucleo Plans Pricing
  plan_count: 0
  slug: nucleo-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Nucleo Rate Limits
  slug: nucleo-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 9.5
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nucleo Domain Security
  slug: nucleo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nucleo Vulnerability Disclosure
  slug: nucleo-vulnerability-disclosure
  summary_line: no policy recorded
slug: nucleo
tags:
- Company
- Healthcare
- Medical Imaging
- Artificial Intelligence
- Radiology
- Oncology
website: https://nucleoresearch.com/
---
