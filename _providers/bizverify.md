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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Hosted MCP server over Streamable HTTP exposing nine tools — get_config, list_jurisdictions, verify_business, search_entities, check_job_status, get_entity, get_entity_history, get_account and purchas
  name: BizVerify MCP Server
  slug: bizverify-mcp-server
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Account API from BizVerify — 5 operation(s) for account.
  name: BizVerify Account API
  slug: bizverify-account-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Auth API from BizVerify — 2 operation(s) for auth.
  name: BizVerify Auth API
  slug: bizverify-auth-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Billing API from BizVerify — 2 operation(s) for billing.
  name: BizVerify Billing API
  slug: bizverify-billing-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Entities API from BizVerify — 2 operation(s) for entities.
  name: BizVerify Entities API
  slug: bizverify-entities-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Meta API from BizVerify — 2 operation(s) for meta.
  name: BizVerify Meta API
  slug: bizverify-meta-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Public API from BizVerify — 2 operation(s) for public.
  name: BizVerify Public API
  slug: bizverify-public-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Search API from BizVerify — 1 operation(s) for search.
  name: BizVerify Search API
  slug: bizverify-search-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Tools API from BizVerify — 2 operation(s) for tools.
  name: BizVerify Tools API
  slug: bizverify-tools-api
- baseURL: https://api.bizverify.co
  baseurl_source: declared
  description: The Verification API from BizVerify — 2 operation(s) for verification.
  name: BizVerify Verification API
  slug: bizverify-verification-api
artifact_total: 23
collections:
- collection_type: open
  name: BizVerify Account API
  slug: open-bizverify-account-api
- collection_type: open
  name: BizVerify Auth API
  slug: open-bizverify-auth-api
- collection_type: open
  name: BizVerify Billing API
  slug: open-bizverify-billing-api
- collection_type: open
  name: BizVerify Entities API
  slug: open-bizverify-entities-api
- collection_type: open
  name: BizVerify Meta API
  slug: open-bizverify-meta-api
- collection_type: open
  name: BizVerify Public API
  slug: open-bizverify-public-api
- collection_type: open
  name: BizVerify Search API
  slug: open-bizverify-search-api
- collection_type: open
  name: BizVerify Tools API
  slug: open-bizverify-tools-api
- collection_type: open
  name: BizVerify Verification API
  slug: open-bizverify-verification-api
- collection_type: open
  name: BizVerify API
  slug: open-bizverify
common:
- group: auth
  href: https://artifacts.apis.io/bizverify/security/bizverify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizverify-domain-security.yml
- group: other
  href: https://artifacts.apis.io/bizverify/capabilities/bizverify-capability-edges.yml
  title: BizVerify Business Capability Map
  type: CapabilityMap
  url: capabilities/bizverify-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/BizVerify/bizverify-mcp/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/BizVerify/bizverify-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://bizverify.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bizverify.co
- group: agent
  href: https://artifacts.apis.io/bizverify/llms/bizverify-llms.txt
  title: ''
  type: LLMSTxt
  url: llms/bizverify-llms.txt
- group: agent
  title: ''
  type: LLMSTxt
  url: https://bizverify.co/llms.txt
- group: other
  href: https://artifacts.apis.io/bizverify/well-known/bizverify-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/bizverify-api-catalog.json
- group: other
  title: ''
  type: APICatalog
  url: https://bizverify.co/.well-known/api-catalog
- group: agent
  title: ''
  type: AgentSkills
  url: https://api.bizverify.co/tools/openai.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://api.bizverify.co/tools/anthropic.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bizverify.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bizverify.co/terms
- group: commercial
  href: https://artifacts.apis.io/bizverify/terms/bizverify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bizverify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bizverify/privacy/bizverify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bizverify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bizverify/eligibility/bizverify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bizverify-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bizverify.co/.well-known/agent-skills/index.json
created: '2026-08-02'
description: 'BizVerify is a business entity verification (KYB) API built for AI agents as much as for developers. It confirms business registrations, status, good standing and available public company details across supported US and international jurisdictions, through a REST API and a hosted MCP server that exposes the same capability as nine tools. The agent surface is the unusual part for a provider this size: alongside the OpenAPI it publishes an llms.txt, a proper RFC 9727 API catalog served as application/linkset+json, per-vendor tool manifests at /tools/openai.json and /tools/anthropic.json, and an open-source MCP client repository. Access is credit-based with a free-tier allowance, and the MCP server answers tools/list without credentials.'
layout: provider
mcp_servers:
- description: ''
  name: BizVerify MCP Server
  slug: mcp
modified: '2026-08-02'
name: BizVerify
nav: Providers
network: true
overview: 'BizVerify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Auth API, Billing API, and 7 more. Tagged areas include Business Verification, KYB, Entity Verification, Compliance, and MCP.


  The BizVerify catalog on APIs.io includes 1 Spectral governance ruleset.


  BizVerify''s developer surface includes documentation and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: BizVerify API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: bizverify-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    - against: base
      contribution: -3.32
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 15.6
    discoverability: 76.7
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 28.1
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bizverify/bizverify-2026-08-07T162603.png
security:
- kind: domain-security
  name: BizVerify Domain Security
  slug: bizverify-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: bizverify
tags:
- Business Verification
- KYB
- Entity Verification
- Compliance
- MCP
- Agent-Native
- Developer Tools
website: https://bizverify.co
---
