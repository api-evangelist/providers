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
- group: agent
  href: https://artifacts.apis.io/allcloud/llms/allcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allcloud-llms.txt
- group: other
  href: https://artifacts.apis.io/allcloud/hosts/allcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/allcloud/vendors/allcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allcloud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://allcloud.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allcloud.io/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://allcloud.io/about-us/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://allcloud.io/services/data-practice/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://allcloud.io/blog/
- group: auth
  href: https://artifacts.apis.io/allcloud/security/allcloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allcloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allcloud/security/allcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allcloud.io
- group: other
  href: https://artifacts.apis.io/allcloud/privacy/allcloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allcloud-privacy-policy.yml
coverage:
  checked: 2026-09-24
  detail: OpenAPI spec endpoint returned 401 and no other machine-readable contract was found.
  evidence:
  - status: 401
    url: https://engage.allcloud.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-24'
description: AllCloud provides AI‑enabled cloud managed services, optimization, security, and migration solutions for enterprise customers. It offers AI strategy, AI on AWS, Salesforce, and Anthropic, as well as cloud platforms, data management, and industry‑specific services for financial services, manufacturing, retail, and SaaS technology firms.
image: https://allcloud.io/wp-content/uploads/2019/08/AllCloud-Homepage-Image.png
layout: provider
modified: '2026-09-24'
name: Allcloud
nav: Providers
network: true
overview: 'Allcloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Managed Service, Cloud Platforms, Security, Financial Services, and Manufacturing.


  Allcloud''s developer surface includes getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allcloud/allcloud-2026-10-11T093642.png
security:
- kind: domain-security
  name: Allcloud Domain Security
  slug: allcloud-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Allcloud Vulnerability Disclosure
  slug: allcloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: allcloud
tags:
- Managed Service
- Cloud Platforms
- Security
- Financial Services
- Manufacturing
- Retail
- Software-as-a-Service
website: https://allcloud.io
---
