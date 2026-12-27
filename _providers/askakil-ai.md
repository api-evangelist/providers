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
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/askakil-ai/llms/askakil-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askakil-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/askakil-ai/mcp/askakil-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askakil-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askakil-ai/well-known/askakil-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askakil-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/askakil-ai/hosts/askakil-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askakil-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/askakil-ai/vendors/askakil-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askakil-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/askakil-ai/security/askakil-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askakil-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askakil.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://askakil.ai/mcp
- group: company
  title: ''
  type: About
  url: https://askakil.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askakil.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askakil.ai/terms
- group: commercial
  href: https://artifacts.apis.io/askakil-ai/terms/askakil-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askakil-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askakil-ai/privacy/askakil-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askakil-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askakil-ai/eligibility/askakil-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askakil-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askakil-ai/ai-preferences/askakil-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askakil-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askakil-ai/data-license/askakil-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askakil-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation is HTML without a discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://askakil.ai/mcp/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Akil provides AI‑ready access to New York City public records, offering a curated toolkit of over 200 data sources such as building permits, school information, and city council actions. By connecting these datasets to AI assistants, Akil enables developers to build intelligent applications that query, explain, and visualize municipal data with source attribution and coverage limits.
image: https://askakil.ai/brand/v3/akil-a-dot.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.askakil.ai requiring an API key.
  name: Akil MCP Server
  slug: askakil-ai-mcp-yml
modified: '2026-11-01'
name: Akil
nav: Providers
network: true
overview: 'Akil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, NYC, Public Records, Artificial Intelligence, and Government.


  Akil''s developer surface includes documentation and 15 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askakil-ai/askakil-ai-2026-12-08T192940.png
security:
- kind: domain-security
  name: Akil Domain Security
  slug: askakil-ai-domain-security
  summary_line: TLSv1.3
slug: askakil-ai
tags:
- Data
- NYC
- Public Records
- Artificial Intelligence
- Government
website: https://askakil.ai/
---
