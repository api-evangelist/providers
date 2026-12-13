---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Datacircle Agentic Access
  operation_count: 8
  slug: datacircle-agentic-access
  summary_line: 8 operations · 3 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: 'Remote Streamable HTTP MCP server, open with no key, answering from the Datacircle sheet of GTM APIs: list_apis lists the GTM APIs on it, and search_plans finds their plans by API, provider or price, '
  name: Datacircle MCP Server
  slug: datacircle-mcp
- baseURL: https://api.datacircle.dev/v1
  baseurl_source: declared
  description: 'Open REST API, no key and no account, at most 60 calls a minute per IP: lists every GTM API on datacircle.dev and every plan of each API, with Datacircle''s score out of 100 for each tested plan (best '
  name: Datacircle API
  slug: datacircle-api
- baseURL: https://api.datacircle.dev
  baseurl_source: declared
  description: 'Your Datacircle account: balance, adding funds, files, API key.'
  name: Datacircle Datacircle API
  slug: datacircle-datacircle-api
- baseURL: https://api.datacircle.dev
  baseurl_source: declared
  description: 'LinkedIn Profile API: Fetchin''s own request, sent to api.datacircle.dev with your Datacircle key and `X-Data-Provider: fetchin`.'
  name: Datacircle Fetchin API
  slug: datacircle-fetchin-api
- baseURL: https://api.datacircle.dev
  baseurl_source: declared
  description: 'LinkedIn Profile API: HarvestAPI''s own request, sent to api.datacircle.dev with your Datacircle key and `X-Data-Provider: harvestapi`.'
  name: Datacircle Harvest API
  slug: datacircle-harvestapi-api
- baseURL: https://api.datacircle.dev
  baseurl_source: declared
  description: 'LinkedIn Profile API: Up2Data''s own request, sent to api.datacircle.dev with your Datacircle key and `X-Data-Provider: up2data`.'
  name: Datacircle Up2 Data API
  slug: datacircle-up2data-api
artifact_total: 22
common:
- group: auth
  href: https://artifacts.apis.io/datacircle/authentication/datacircle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datacircle-authentication.yml
- group: build
  href: https://artifacts.apis.io/datacircle/packages/datacircle-packages.yml
  title: ''
  type: SDKs
  url: packages/datacircle-packages.yml
- group: build
  href: https://artifacts.apis.io/datacircle/packages/datacircle-packages.yml
  title: ''
  type: Packages
  url: packages/datacircle-packages.yml
- group: build
  href: https://artifacts.apis.io/datacircle/integrations/datacircle-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datacircle-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/datacircle/llms/datacircle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datacircle-llms.txt
- group: agent
  href: https://artifacts.apis.io/datacircle/mcp/datacircle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datacircle-mcp.yml
- group: docs
  title: ''
  type: Documentation
  url: https://datacircle.dev/docs/mcp
- group: agent
  href: https://artifacts.apis.io/datacircle/well-known/datacircle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datacircle-well-known.yml
- group: other
  href: https://artifacts.apis.io/datacircle/hosts/datacircle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datacircle-hosts.yml
- group: auth
  href: https://artifacts.apis.io/datacircle/security/datacircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacircle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datacircle.dev
- group: docs
  title: ''
  type: Documentation
  url: https://datacircle.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://datacircle.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waynehamadi/datacircle
- group: start
  title: ''
  type: Login
  url: https://datacircle.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datacircle.dev/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datacircle-org
- group: other
  title: ''
  type: X
  url: https://x.com/datacircle_dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datacircle.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://datacircle.dev/support
- group: commercial
  href: https://artifacts.apis.io/datacircle/terms/datacircle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datacircle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datacircle/privacy/datacircle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datacircle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datacircle/eligibility/datacircle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datacircle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datacircle/ai-preferences/datacircle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datacircle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datacircle/data-license/datacircle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datacircle-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://datacircle.dev/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.datacircle.dev/.well-known/agent-skills/index.json
created: '2026-10-09'
description: Datacircle benchmarks go-to-market (GTM) data APIs from third-party providers and publishes the results on datacircle.dev. It offers an open REST API (api.datacircle.dev/v1) and a public MCP server, both free with no key, that answer from the Datacircle sheet of GTM APIs -- listing the APIs it covers and searching their plans by API, provider or price, each with its score. Datacircle does not itself sell data APIs.
image: https://datacircle.dev/og-datacircle-lists-all-the-gtm-apis.jpg
json_schemas:
- name: Balance
  property_count: 5
  slug: datacircle-balance
- name: FetchinProfileResponse
  property_count: 67
  slug: datacircle-fetchin-profile-response
- name: File
  property_count: 8
  slug: datacircle-file
- name: HarvestApiProfileResponse
  property_count: 11
  slug: datacircle-harvest-api-profile-response
- name: PostApiEbayProductAsyncRequest
  property_count: 5
  slug: datacircle-post-api-ebay-product-async-request
- name: PostMcpRequest
  property_count: 3
  slug: datacircle-post-mcp-request
- name: Up2DataEnrichResponse
  property_count: 3
  slug: datacircle-up2-data-enrich-response
jsonld:
- class_count: 2
  name: Datacircle Context
  property_count: 8
  slug: datacircle-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.datacircle.dev over streamable HTTP; 2 tools listed.
  name: Datacircle MCP Server
  slug: datacircle-mcp-server
modified: '2026-12-05'
name: Datacircle
nav: Providers
network: true
overview: 'Datacircle publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Datacircle API, Fetchin API, and 4 more. Tagged areas include Company, B2B Data, MCP, API Directory, and Benchmarks.


  The Datacircle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datacircle''s developer surface includes authentication, documentation, API reference, support, and 23 more developer resources.'
plans:
- name: Datacircle Plans Pricing
  plan_count: 3
  slug: datacircle-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Datacircle Rate Limits
  slug: datacircle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Datacircle API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 4
  slug: datacircle-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 13.3
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.32
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.5
    catalog_earned_first_party: 20.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 41.3
    discoverability: 90.0
    operational_transparency: 23.8
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 16.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datacircle/datacircle-2026-10-11T103549.png
security:
- kind: authentication
  name: Datacircle Authentication
  slug: datacircle-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Datacircle Domain Security
  slug: datacircle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: datacircle-reset-key-and-check-balance
  slug: datacircle-reset-key-and-check-balance
slug: datacircle
tags:
- Company
- B2B Data
- MCP
- API Directory
- Benchmarks
- Open Data
website: https://datacircle.dev
---
