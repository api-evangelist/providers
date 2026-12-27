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
- group: build
  href: https://artifacts.apis.io/sapiens/integrations/sapiens-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sapiens-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sapiens.com/
- group: other
  href: https://artifacts.apis.io/sapiens/hosts/sapiens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sapiens-hosts.yml
- group: other
  href: https://artifacts.apis.io/sapiens/vendors/sapiens-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sapiens-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sapiens/security/sapiens-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sapiens-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sapiens/security/sapiens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapiens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sapiens.com
- group: company
  title: ''
  type: Blog
  url: https://sapiens.com/resource/blog/
- group: other
  title: ''
  type: Leadership
  url: https://sapiens.com/about/leadership/
- group: company
  title: ''
  type: Newsroom
  url: https://sapiens.com/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sapiens.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.sapiens.com/sapiens/?id=csm_login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sapiens.com/legal-notice/
- group: commercial
  href: https://artifacts.apis.io/sapiens/terms/sapiens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sapiens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sapiens/privacy/sapiens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sapiens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sapiens/compliance/sapiens-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sapiens-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/sapiens/data-license/sapiens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sapiens-data-license.yml
created: '2026-10-13'
description: 'Sapiens International (NASDAQ: SPNS) provides core, digital and data software for the insurance industry, including IDITSuite (P&C), CoreSuite (Life & Pensions) and ReinsuranceMaster. Sapiens describes its platform as API-based, but publishes no public developer portal, API reference or machine-readable contract; API access is through customer and partner engagements. The website returned a bot challenge (HTTP 403) to automated reads on 2026-10-13.'
image: https://sapiens.com/wp-content/uploads/2026/05/Sapiens_Logo_full_color_RGB-scaled.png
layout: provider
modified: '2026-10-13'
name: Sapiens International
nav: Providers
network: true
overview: 'Sapiens International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurance Software, and Financial Services.


  Sapiens International''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sapiens/sapiens-2026-11-03T142715.png
security:
- kind: domain-security
  name: Sapiens International Domain Security
  slug: sapiens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sapiens International Trust Center
  slug: sapiens-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: sapiens
tags:
- Company
- Insurance
- Insurance Software
- Financial Services
website: https://sapiens.com
---
