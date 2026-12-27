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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/cloudian/cli/cloudian-cli.yml
  title: ''
  type: CLI
  url: cli/cloudian-cli.yml
- group: auth
  href: https://artifacts.apis.io/cloudian/authentication/cloudian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudian-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudian/conformance/cloudian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudian-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudian/llms/cloudian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudian-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudian/hosts/cloudian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudian-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudian/vendors/cloudian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudian-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudian/packages/cloudian-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudian-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudian/packages/cloudian-packages.yml
  title: ''
  type: Packages
  url: packages/cloudian-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudian.com/disclosures/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://cloudian.com/support/
- group: auth
  title: ''
  type: Security
  url: https://cloudian.com/solutions/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudian.com/privacy-policy-2/
- group: company
  title: ''
  type: Newsroom
  url: https://cloudian.com/press/cloud-data-repatriation-survey/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudian.com/guides/veeam/
- group: company
  title: ''
  type: Blog
  url: https://cloudian.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudian
- group: auth
  href: https://artifacts.apis.io/cloudian/security/cloudian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudian.com
- group: commercial
  href: https://artifacts.apis.io/cloudian/terms/cloudian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudian/privacy/cloudian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudian/eligibility/cloudian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudian-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudian/ai-preferences/cloudian-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudian-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudian/data-license/cloudian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudian-data-license.yml
coverage:
  checked: 2026-10-09 'Cloudian provides an AI‑ready, exabyte‑scale object storage platform designed for enterprise workloads. Its software‑defined storage solution offers on‑premises security, S3 compatibility, and high performance for AI and data‑intensive applications. Founded to simplify data protection and enable modern cloud‑native architectures, Cloudian serves global customers across industries with robust, scalable storage infrastructure.'
  detail: Developer pages return a 404 page not found and the site is heavily JavaScript‑rendered, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://cloudian.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: Cloudian offers object storage products such as HyperStore, HyperScale AIDP, and HyperIQ for enterprises, government agencies, and service providers. Its solutions provide S3‑compatible, on‑premises and hybrid cloud storage for AI workloads, data lakes, backup, and ransomware protection. The company targets sectors including financial services, healthcare, education, and telecommunications.
image: https://cloudian.com/wp-content/uploads/2020/02/Cloudian-featured-image.jpg
layout: provider
modified: '2026-10-09'
name: Cloudian
nav: Providers
network: true
overview: 'Cloudian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Object Storage, Artificial Intelligence, and Enterprise.


  Cloudian''s developer surface includes CLI, authentication, support, documentation, engineering blog, and 18 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 22.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudian/cloudian-2026-11-03T124523.png
security:
- kind: authentication
  name: Cloudian Authentication
  slug: cloudian-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloudian Domain Security
  slug: cloudian-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudian
tags:
- Company
- Storage
- Object Storage
- Artificial Intelligence
- Enterprise
website: https://cloudian.com
---
