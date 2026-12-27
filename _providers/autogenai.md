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
- group: auth
  title: ''
  type: Compliance
  url: https://trust.autogenai.com/
- group: agent
  href: https://artifacts.apis.io/autogenai/well-known/autogenai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autogenai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autogenai/hosts/autogenai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autogenai-hosts.yml
- group: other
  href: https://artifacts.apis.io/autogenai/vendors/autogenai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autogenai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://autogenai.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autogenai.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://autogenai.com/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://autogenai.com/blog/words-matter/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autogenai
- group: auth
  href: https://artifacts.apis.io/autogenai/security/autogenai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autogenai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autogenai/security/autogenai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autogenai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autogenai.com
- group: other
  href: https://artifacts.apis.io/autogenai/privacy/autogenai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autogenai-privacy-policy.yml
coverage:
  checked: '2026-09-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host despite accessible documentation pages.
  evidence:
  - status: 200
    url: https://api.autogenai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Autogenai provides AI-powered proposal writing solutions for businesses and government agencies. Their platform offers tools for qualifying, extracting, managing, writing, researching, and reviewing content, with integrations and security features. AutogenAI aims to streamline proposal creation, improve win rates, and support impact pilots in public services, serving enterprise, federal, and grant‑writing sectors.
image: https://autogenai.com/wp-content/uploads/2024/10/og-image-min.jpg
layout: provider
modified: '2026-09-26'
name: Autogenai
nav: Providers
network: true
overview: 'Autogenai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Proposal Writing, Enterprise, Government, and Software-as-a-Service.


  Autogenai''s developer surface includes changelog, engineering blog, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autogenai/autogenai-2026-10-11T100925.png
security:
- kind: domain-security
  name: Autogenai Domain Security
  slug: autogenai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Autogenai Trust Center
  slug: autogenai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR, FIPS 140
slug: autogenai
tags:
- Artificial Intelligence
- Proposal Writing
- Enterprise
- Government
- Software-as-a-Service
website: https://autogenai.com
---
