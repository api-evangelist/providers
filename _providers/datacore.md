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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datacore.com/feed/
- group: auth
  href: https://artifacts.apis.io/datacore/security/datacore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.datacore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datacore.com/
- group: operate
  title: ''
  type: Support
  url: https://datacore.custhelp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.datacore.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DataCoreSoftware
- group: start
  title: ''
  type: SignUp
  url: https://www.datacore.com/company/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datacore.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datacore.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/datacore/terms/datacore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datacore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datacore/privacy/datacore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datacore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datacore/eligibility/datacore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datacore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datacore/ai-preferences/datacore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datacore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datacore/data-license/datacore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datacore-data-license.yml
created: '2026-07-17'
description: DataCore Software is a software-defined storage and data management vendor serving approximately 15,000 customers worldwide, from Fortune 500 enterprises to small and medium businesses. Its portfolio includes SANsymphony (SAN and HCI storage virtualization), Swarm (scalable S3-compatible object storage for archives and backups), Nexus (a high-performance parallel file system for HPC and AI workloads), Puls8 (container-native persistent storage for Kubernetes), and StarWind hyperconverged infrastructure for edge, ROBO, and SMB deployments. DataCore does not publish a public developer portal or OpenAPI-described REST API; programmatic access is delivered through product-embedded interfaces and open-source integration plugins (CSI, Docker Volume Plugin, OpenStack Cinder) maintained on its GitHub organization.
image: https://s26500.pcdn.co/wp-content/uploads/2025/12/2025-DC-OG-Default-Image.jpg.optimal.jpg
layout: provider
modified: '2026-10-06'
name: Datacore
nav: Providers
network: true
overview: 'Datacore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Software-Defined Storage, Object Storage, and Data Management.


  Datacore''s developer surface includes documentation, support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datacore/datacore-2026-07-25T211310.png
security:
- kind: domain-security
  name: Datacore Domain Security
  slug: datacore-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: datacore
tags:
- Company
- Storage
- Software-Defined Storage
- Object Storage
- Data Management
- Kubernetes
- Hyperconverged Infrastructure
- HPC
website: http://www.datacore.com/
---
