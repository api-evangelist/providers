---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DocNexus Agentic Access
  operation_count: 21
  slug: docnexus-ai-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- description: Remote MCP connectors that let Claude, ChatGPT, Gemini, Copilot and Cursor run read-only DocNexus Advanced Search (https://mcp.docnexus.ai/mcp) and NexusIQ claims analysis (https://mcp.docnexus.ai/nex
  name: DocNexus MCP
  slug: docnexus-mcp
- baseURL: https://api.docnexus.ai
  baseurl_source: declared
  description: The Provider Profile v2 API from DocNexus, for provider profile v2.
  name: DocNexus Provider Profile v2 API
  slug: docnexus-ai-provider-profile-v2-api
- baseURL: https://api.docnexus.ai
  baseurl_source: declared
  description: The Provider Profile v3 API from DocNexus, for provider profile v3.
  name: DocNexus Provider Profile v3 API
  slug: docnexus-ai-provider-profile-v3-api
- baseURL: https://api.docnexus.ai
  baseurl_source: declared
  description: The Provider Search v2 API from DocNexus, for provider search v2.
  name: DocNexus Provider Search v2 API
  slug: docnexus-ai-provider-search-v2-api
- baseURL: https://api.docnexus.ai
  baseurl_source: declared
  description: The Provider Search v3 API from DocNexus, for provider search v3.
  name: DocNexus Provider Search v3 API
  slug: docnexus-ai-provider-search-v3-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/docnexus-ai/agentic-access/docnexus-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docnexus-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/rules/docnexus-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/docnexus-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/json-ld/docnexus-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docnexus-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/docnexus-ai/vocabulary/docnexus-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docnexus-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docnexus-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/data-model/docnexus-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docnexus-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/conventions/docnexus-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docnexus-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/docnexus-ai/authentication/docnexus-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docnexus-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/docnexus-ai/scopes/docnexus-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/docnexus-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/docnexus-ai/lifecycle/docnexus-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/docnexus-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/lifecycle/docnexus-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docnexus-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/errors/docnexus-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docnexus-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docnexus-ai/conformance/docnexus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docnexus-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/docnexus-ai/overlays/docnexus-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/docnexus-ai-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/docnexus-ai/mcp/docnexus-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/docnexus-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/docnexus-ai/mcp/docnexus-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docnexus-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docnexus-ai/well-known/docnexus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docnexus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/docnexus-ai/hosts/docnexus-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docnexus-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/docnexus-ai/integrations/docnexus-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/docnexus-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docnexus-ai/vendors/docnexus-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docnexus-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/docnexus-ai/packages/docnexus-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/docnexus-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/docnexus-ai/packages/docnexus-ai-packages.yml
  title: ''
  type: Packages
  url: packages/docnexus-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/docnexus-ai/security/docnexus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docnexus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docnexus.ai/
- group: company
  title: ''
  type: Blog
  url: https://docnexus.ai/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docnexus.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp.docnexus.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://mcp.docnexus.ai/support
- group: operate
  title: ''
  type: Contact
  url: https://docnexus.ai/contact
- group: company
  title: ''
  type: About
  url: https://docnexus.ai/about
- group: start
  title: ''
  type: Login
  url: https://platform.docnexus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.docnexus.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.docnexus.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docnexusai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docnexus
- group: other
  title: ''
  type: X
  url: https://x.com/DocNexusAI
created: '2026-12-24'
description: DocNexus is an AI-powered healthcare intelligence and real-world data (RWD) platform for life sciences companies. Its NexusIQ Super Agent answers strategic questions in natural language across healthcare provider (HCP), key opinion leader (KOL), publication, clinical trial, industry payment and claims data, alongside products such as Lumina analytics dashboards, HCP & KOL Compass, Advanced Search, Hospital 360 Navigator and AI reports. DocNexus exposes a REST API and a remote MCP connector (mcp.docnexus.ai) that lets AI assistants such as Claude, ChatGPT, Gemini and Copilot run read-only provider, KOL, executive and organization search over de-identified claims data using a DocNexus account.
image: https://docnexus.ai/lovable-uploads/0e7ca524-ea7d-450a-9753-cd61e9f5f5fc.png
json_schemas:
- name: AutocompleteOption
  property_count: 8
  slug: docnexus-ai-autocomplete-option
- name: GeneralInfoResponse
  property_count: 5
  slug: docnexus-ai-general-info-response
- name: ProviderAutoCompleteResult
  property_count: 7
  slug: docnexus-ai-provider-auto-complete-result
- name: ProviderOverviewResponse
  property_count: 8
  slug: docnexus-ai-provider-overview-response
- name: ProviderPublicationArticlesResponse
  property_count: 2
  slug: docnexus-ai-provider-publication-articles-response
- name: ProviderPublicationDataResponse
  property_count: 7
  slug: docnexus-ai-provider-publication-data-response
jsonld:
- class_count: 48
  name: Docnexus Ai Context
  property_count: 98
  slug: docnexus-ai-context
layout: provider
mcp_servers:
- description: 'DocNexus runs two hosted, read-only remote MCP connectors: Advanced Search (https://mcp.docnexus.ai/mcp) for US provider, KOL, executive and organization search over de-identified claims data, and Nex'
  name: DocNexus MCP
  slug: docnexus-mcp
modified: '2026-12-24'
name: DocNexus
nav: Providers
network: true
overview: 'DocNexus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Provider Profile v2 API, Provider Profile v3 API, Provider Search v2 API, and 2 more. Tagged areas include Company, Healthcare, Life Sciences, Real-World Data, and Artificial Intelligence.


  The DocNexus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DocNexus'' developer surface includes authentication, engineering blog, support, documentation, API reference, and 31 more developer resources.'
plans:
- name: DocNexus Plans Pricing
  plan_count: 0
  slug: docnexus-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: DocNexus Rate Limits
  slug: docnexus-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: DocNexus API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 9
  slug: docnexus-ai-rules
scopes:
- name: DocNexus Scopes
  scope_count: 4
  slug: docnexus-ai-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.76
      facet: regulatory
      mean: 12.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 70.3
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DocNexus Authentication
  slug: docnexus-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DocNexus Domain Security
  slug: docnexus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: look-up-a-provider-profile
  slug: docnexus-ai-look-up-a-provider-profile
  url: https://artifacts.apis.io/docnexus-ai/skills/docnexus-ai-look-up-a-provider-profile.md
- name: research-a-provider-footprint
  slug: docnexus-ai-research-a-provider-footprint
  url: https://artifacts.apis.io/docnexus-ai/skills/docnexus-ai-research-a-provider-footprint.md
- name: search-providers
  slug: docnexus-ai-search-providers
  url: https://artifacts.apis.io/docnexus-ai/skills/docnexus-ai-search-providers.md
slug: docnexus-ai
tags:
- Company
- Healthcare
- Life Sciences
- Real-World Data
- Artificial Intelligence
- Healthcare Providers
- Claims Data
- MCP
website: https://docnexus.ai/
---
