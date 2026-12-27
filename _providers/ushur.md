---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: 'REST API for the Ushur customer experience automation platform. Documented operations (per the official UshurNodeSDK) include logging in to a tenant instance, initiating campaign engagements with end '
  name: Ushur Platform API
  slug: ushur-platform-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ushur/security/ushur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ushur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ushur.ai
- group: company
  title: ''
  type: Blog
  url: https://ushur.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ushur.com
- group: operate
  title: ''
  type: Support
  url: https://ushur.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UshurInc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ushur.ai/legal
- group: auth
  href: https://artifacts.apis.io/ushur/security/ushur-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ushur-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ushur.ai/security-and-compliance
- group: company
  title: ''
  type: Partners
  url: https://ushur.ai/partners
- group: build
  href: https://artifacts.apis.io/ushur/packages/ushur-packages.yml
  title: ''
  type: Packages
  url: packages/ushur-packages.yml
- group: build
  href: https://artifacts.apis.io/ushur/packages/ushur-packages.yml
  title: ''
  type: SDKs
  url: packages/ushur-packages.yml
- group: agent
  href: https://artifacts.apis.io/ushur/llms/ushur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ushur-llms.txt
- group: design
  href: https://artifacts.apis.io/ushur/conformance/ushur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ushur-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ushur/authentication/ushur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ushur-authentication.yml
- group: other
  href: https://artifacts.apis.io/ushur/privacy/ushur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ushur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ushur/compliance/ushur-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ushur-compliance.yml
created: '2026-07-17'
description: Ushur is an agentic AI platform for customer experience automation (CXA) in regulated industries, including healthcare, insurance, and financial services. Enterprises use Ushur Studio, AI Agents, the Invisible App, intelligent document automation, and the platform's REST APIs and prebuilt integrations to automate end-to-end member, patient, and policyholder journeys across SMS, email, voice, and web channels, with HIPAA, HITRUST, SOC 2, and PCI DSS compliance built in.
image: https://cdn.prod.website-files.com/66b170e39e75a071ecd6a1e1/69319b90541bfce5aeeadec3_Home%20OG.png
layout: provider
modified: '2026-07-21'
name: Ushur
nav: Providers
network: true
overview: 'Ushur is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Experience, Automation, and Healthcare.


  Ushur''s developer surface includes engineering blog, documentation, support, authentication, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 16.6
      score: 17.5
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ushur/ushur-2026-09-02T165242.png
security:
- kind: authentication
  name: Ushur Authentication
  slug: ushur-authentication
  summary_line: session-login/otp · 2 schemes
- kind: domain-security
  name: Ushur Domain Security
  slug: ushur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ushur Trust Center
  slug: ushur-trust-center
  summary_line: HITRUST r2, SOC 2, HIPAA, PCI DSS, ISO 27001, GDPR, CCPA, PIPEDA
slug: ushur
tags:
- Company
- Artificial Intelligence
- Customer Experience
- Automation
- Healthcare
- Insurance
- Financial Services
- Agents
website: https://ushur.ai
---
