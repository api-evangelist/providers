---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OasisSecurity
- group: company
  title: ''
  type: Website
  url: https://oasis.security
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oasis.security
- group: company
  title: ''
  type: Blog
  url: https://www.oasis.security/blog
- group: operate
  title: ''
  type: Support
  url: https://www.oasis.security/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oasis.security/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oasis.security/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://oasis.security
- group: auth
  href: https://artifacts.apis.io/oasis-security/security/oasis-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oasis-security-domain-security.yml
- group: design
  href: https://artifacts.apis.io/oasis-security/conformance/oasis-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oasis-security-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/oasis-security/terms/oasis-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oasis-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oasis-security/privacy/oasis-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oasis-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oasis-security/eligibility/oasis-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oasis-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oasis-security/data-license/oasis-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oasis-security-data-license.yml
created: '2026-07-17'
description: Oasis Security is an enterprise Non-Human Identity Management (NHIM) and agentic access management platform that discovers, governs, and secures non-human identities — service accounts, API keys, secrets, certificates, and AI agents — across cloud and on-premises environments. The platform focuses on understanding access intent rather than static roles, enabling enterprises to adopt AI and automation securely at scale. Oasis targets enterprise security teams through a sales-led (demo-request) motion rather than a self-service developer product, and does not publish a public API, OpenAPI specification, or developer portal; its product documentation is a login-gated knowledge base.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oasis-security.png
layout: provider
modified: '2026-07-20'
name: Oasis Security
nav: Providers
network: true
overview: 'Oasis Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Non-Human Identity, Identity and Access Management, and AI Agents.


  Oasis Security''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oasis-security/oasis-security-2026-08-07T185901.png
security:
- kind: domain-security
  name: Oasis Security Domain Security
  slug: oasis-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oasis-security
tags:
- Company
- Security
- Non-Human Identity
- Identity and Access Management
- AI Agents
- Cloud Security
- Cybersecurity
website: https://oasis.security
---
