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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/archerionlabs-com/mcp/archerionlabs-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/archerionlabs-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/archerionlabs-com/hosts/archerionlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archerionlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/archerionlabs-com/vendors/archerionlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archerionlabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archerionlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archerionlabs.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://archerionlabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/archerionlabs
- group: auth
  href: https://artifacts.apis.io/archerionlabs-com/security/archerionlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archerionlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archerionlabs.com/
- group: commercial
  href: https://artifacts.apis.io/archerionlabs-com/terms/archerionlabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archerionlabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archerionlabs-com/privacy/archerionlabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archerionlabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archerionlabs-com/eligibility/archerionlabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archerionlabs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/archerionlabs-com/ai-preferences/archerionlabs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/archerionlabs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/archerionlabs-com/data-license/archerionlabs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archerionlabs-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: error
    url: https://api.archerionlabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Archerion Labs is an independent AI lab focused on building shared memory and tools for AI workflows. Their flagship product NASC provides persistent conversational context across AI models, enabling teams to retain knowledge from prior interactions. They also offer Sling Source for emergency assistance, Speed Reader for accelerated text consumption, and a suite of AI‑enhanced utilities. Founded by a firefighter, the company emphasizes reliability and safety in AI applications, targeting both enterprise and consumer use cases.
image: https://archerionlabs.com/opengraph-image?ac41242aa95f346b
layout: provider
modified: '2026-10-29'
name: archerionlabs-com
nav: Providers
network: true
overview: 'archerionlabs-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Tools, and Enterprise.


  archerionlabs-com''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archerionlabs-com/archerionlabs-com-2026-11-03T121059.png
security:
- kind: domain-security
  name: archerionlabs-com Domain Security
  slug: archerionlabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archerionlabs-com
tags:
- Company
- Artificial Intelligence
- Memory
- Tools
- Enterprise
website: https://archerionlabs.com/
---
