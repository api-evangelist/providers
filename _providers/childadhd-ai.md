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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ADHD in Children Agentic Access
  operation_count: 4
  slug: childadhd-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://childadhd.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Clinician-reviewed editorial content.
  name: ADHD in Children Articles API
  slug: childadhd-ai-articles-api
- baseURL: https://childadhd.ai
  baseurl_source: declared
  description: Model Context Protocol transport.
  name: ADHD in Children MCP API
  slug: childadhd-ai-mcp-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/childadhd-ai/capabilities/childadhd-ai-capability-edges.yml
  title: ADHD in Children Business Capability Map
  type: CapabilityMap
  url: capabilities/childadhd-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/childadhd-ai/agentic-access/childadhd-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/childadhd-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/rules/childadhd-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/childadhd-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/json-ld/childadhd-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/childadhd-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/childadhd-ai/vocabulary/childadhd-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/childadhd-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/childadhd-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/data-model/childadhd-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/childadhd-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/conventions/childadhd-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/childadhd-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/childadhd-ai/authentication/childadhd-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/childadhd-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/errors/childadhd-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/childadhd-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/childadhd-ai/conformance/childadhd-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/childadhd-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/childadhd-ai/overlays/childadhd-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/childadhd-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/childadhd-ai/llms/childadhd-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/childadhd-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/childadhd-ai/a2a/childadhd-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/childadhd-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/childadhd-ai/mcp/childadhd-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/childadhd-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/childadhd-ai/mcp/childadhd-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/childadhd-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/childadhd-ai/well-known/childadhd-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/childadhd-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/childadhd-ai/hosts/childadhd-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/childadhd-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/childadhd-ai/integrations/childadhd-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/childadhd-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/childadhd-ai/vendors/childadhd-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/childadhd-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/childadhd-ai/security/childadhd-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/childadhd-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://childadhd.ai/
- group: company
  title: ''
  type: About
  url: https://childadhd.ai/about
- group: company
  title: ''
  type: Blog
  url: https://childadhd.ai/articles
- group: operate
  title: ''
  type: Support
  url: https://childadhd.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://childadhd.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://childadhd.ai/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://childadhd.ai/sitemap.xml
- group: other
  title: ''
  type: APICatalog
  url: https://childadhd.ai/.well-known/api-catalog
- group: other
  title: ''
  type: ParentCompany
  url: https://www.emorahealth.com/
- group: other
  href: https://artifacts.apis.io/childadhd-ai/privacy/childadhd-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/childadhd-ai-privacy-policy.yml
created: '2026-11-03'
description: 'ADHD in Children (childadhd.ai) is an evidence-based resource for parents and caregivers of children ages 5–12 with ADHD, offering clinician-reviewed guides, a self-guided screener, articles on diagnosis, medication and school, and a glossary. It is published and sponsored by Emora Health, Inc., a pediatric and adolescent mental-health practice whose licensed clinicians review every article. The site publishes machine-readable access for agents: llms.txt, a JSON article index and search API (/api/v1/articles), an MCP server card and HTTP MCP endpoint, agent-skills index and an RFC 9727 API catalog.'
image: https://childadhd.ai/asset/logo-full.svg
json_schemas:
- name: ArticleList
  property_count: 3
  slug: childadhd-ai-article-list
- name: Article
  property_count: 2
  slug: childadhd-ai-article
jsonld:
- class_count: 4
  name: Childadhd Ai Context
  property_count: 11
  slug: childadhd-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at childadhd.ai over streamable HTTP; 6 tools listed.
  name: ADHD in Children MCP Server
  slug: adhd-in-children
modified: '2026-11-03'
name: ADHD in Children
nav: Providers
network: true
overview: 'ADHD in Children publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Articles API and MCP API. Tagged areas include Company, ADHD, Pediatric Mental Health, Parenting, and Health Information.


  The ADHD in Children catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ADHD in Children''s developer surface includes authentication, engineering blog, support, and 28 more developer resources.'
plans:
- name: ADHD in Children Plans Pricing
  plan_count: 0
  slug: childadhd-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: ADHD in Children Rate Limits
  slug: childadhd-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ADHD in Children API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: childadhd-ai-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 12.1
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.84
  coverage:
    artifact_dirs: 31
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/childadhd-ai/childadhd-ai-2026-12-08T195928.png
security:
- kind: authentication
  name: ADHD in Children Authentication
  slug: childadhd-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ADHD in Children Domain Security
  slug: childadhd-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: browse-article-index
  slug: childadhd-ai-browse-article-index
  url: https://artifacts.apis.io/childadhd-ai/skills/childadhd-ai-browse-article-index.md
- name: call-mcp-tool
  slug: childadhd-ai-call-mcp-tool
  url: https://artifacts.apis.io/childadhd-ai/skills/childadhd-ai-call-mcp-tool.md
- name: search-and-read-articles
  slug: childadhd-ai-search-and-read-articles
  url: https://artifacts.apis.io/childadhd-ai/skills/childadhd-ai-search-and-read-articles.md
slug: childadhd-ai
tags:
- Company
- ADHD
- Pediatric Mental Health
- Parenting
- Health Information
- Behavioral Health
- MCP
- Content API
website: https://childadhd.ai/
---
