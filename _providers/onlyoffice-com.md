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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/onlyoffice-com/plans/onlyoffice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlyoffice-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onlyoffice-com/changelog/onlyoffice-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onlyoffice-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.onlyoffice.com/security
- group: design
  href: https://artifacts.apis.io/onlyoffice-com/conformance/onlyoffice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onlyoffice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onlyoffice-com/llms/onlyoffice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlyoffice-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/onlyoffice-com/well-known/onlyoffice-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onlyoffice-com-security.txt
- group: auth
  href: https://artifacts.apis.io/onlyoffice-com/well-known/onlyoffice-com-onlyoffice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onlyoffice-com-onlyoffice-security.txt
- group: agent
  href: https://artifacts.apis.io/onlyoffice-com/well-known/onlyoffice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlyoffice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlyoffice-com/hosts/onlyoffice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onlyoffice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onlyoffice-com/vendors/onlyoffice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onlyoffice-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.onlyoffice.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.onlyoffice.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ONLYOFFICE/
- group: start
  title: ''
  type: GettingStarted
  url: https://helpcenter.onlyoffice.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/onlyoffice-com/security/onlyoffice-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onlyoffice-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onlyoffice-com/security/onlyoffice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onlyoffice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onlyoffice-com/security/onlyoffice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlyoffice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onlyoffice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onlyoffice.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.onlyoffice.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onlyoffice.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.onlyoffice.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.onlyoffice.com/support-contact-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onlyoffice.com/legalterms
created: '2026-11-19'
description: ONLYOFFICE provides a private AI‑powered office suite for document editing, collaboration, workflow automation and integration. It offers cloud‑hosted and on‑premises deployments, supports open standards, and emphasizes data security and control for enterprises and individuals alike. The platform includes editors for text documents, spreadsheets, presentations, and PDF tools, all extendable via APIs and SDKs.
image: https://download.onlyoffice.com/assets/fb/fb_icon_325x325.jpg
layout: provider
modified: '2026-11-19'
name: ONLYOFFICE
nav: Providers
network: true
overview: 'ONLYOFFICE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Office Suite, Collaboration, Artificial Intelligence, and Document Editing.


  ONLYOFFICE''s developer surface includes changelog, signup flow, getting-started guide, documentation, API reference, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: ONLYOFFICE Plans Pricing
  plan_count: 3
  slug: onlyoffice-com-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ONLYOFFICE Domain Security
  slug: onlyoffice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ONLYOFFICE Vulnerability Disclosure
  slug: onlyoffice-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ONLYOFFICE Trust Center
  slug: onlyoffice-com-trust-center
  summary_line: HIPAA, GDPR
slug: onlyoffice-com
tags:
- Company
- Office Suite
- Collaboration
- Artificial Intelligence
- Document Editing
website: https://onlyoffice.com/
---
