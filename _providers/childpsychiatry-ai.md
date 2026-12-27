---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  name: Psychiatry for Children Agentic Access
  operation_count: 4
  slug: childpsychiatry-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://childpsychiatry.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Clinician-reviewed editorial content.
  name: Psychiatry for Children Articles API
  slug: childpsychiatry-ai-articles-api
- baseURL: https://childpsychiatry.ai
  baseurl_source: declared
  description: Model Context Protocol transport.
  name: Psychiatry for Children MCP API
  slug: childpsychiatry-ai-mcp-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/capabilities/childpsychiatry-ai-capability-edges.yml
  title: Psychiatry for Children Business Capability Map
  type: CapabilityMap
  url: capabilities/childpsychiatry-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/childpsychiatry-ai/integrations/childpsychiatry-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/childpsychiatry-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/childpsychiatry-ai/agentic-access/childpsychiatry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/childpsychiatry-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/rules/childpsychiatry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/childpsychiatry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/json-ld/childpsychiatry-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/childpsychiatry-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/vocabulary/childpsychiatry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/childpsychiatry-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/childpsychiatry-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/data-model/childpsychiatry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/childpsychiatry-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/conventions/childpsychiatry-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/childpsychiatry-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/childpsychiatry-ai/lifecycle/childpsychiatry-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/childpsychiatry-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/lifecycle/childpsychiatry-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/childpsychiatry-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/errors/childpsychiatry-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/childpsychiatry-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/errors/childpsychiatry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/childpsychiatry-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/childpsychiatry-ai/conformance/childpsychiatry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/childpsychiatry-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/overlays/childpsychiatry-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/childpsychiatry-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/childpsychiatry-ai/llms/childpsychiatry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/childpsychiatry-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/a2a/childpsychiatry-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/childpsychiatry-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/childpsychiatry-ai/mcp/childpsychiatry-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/childpsychiatry-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/childpsychiatry-ai/mcp/childpsychiatry-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/childpsychiatry-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/childpsychiatry-ai/well-known/childpsychiatry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/childpsychiatry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/hosts/childpsychiatry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/childpsychiatry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/vendors/childpsychiatry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/childpsychiatry-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/childpsychiatry-ai/security/childpsychiatry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/childpsychiatry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://childpsychiatry.ai/
- group: company
  title: ''
  type: Blog
  url: https://childpsychiatry.ai/articles
- group: operate
  title: ''
  type: Support
  url: https://childpsychiatry.ai/contact
- group: company
  title: ''
  type: About
  url: https://childpsychiatry.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://childpsychiatry.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emorahealth.com/terms
- group: agent
  title: ''
  type: LLMsTxt
  url: https://childpsychiatry.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/childpsychiatry-ai/privacy/childpsychiatry-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/childpsychiatry-ai-privacy-policy.yml
created: '2026-11-03'
description: Psychiatry for Children (childpsychiatry.ai) is a pediatric psychiatry and medication decision-making resource for parents and caregivers of children ages 5-12, covering psychiatric evaluations, medication decisions and second opinions explained by clinicians. Its editorial content is sponsored and clinician-reviewed by Emora Health, Inc., a virtual behavioral-health practice for children, teens and parents. The microsite publishes a JSON article index and search API, an llms.txt index and an MCP endpoint for agents.
image: https://childpsychiatry.ai/childpsychiatry/opengraph-image-sknur4?c9df734076031bd0
json_schemas:
- name: ArticleList
  property_count: 3
  slug: childpsychiatry-ai-article-list
- name: Article
  property_count: 2
  slug: childpsychiatry-ai-article
jsonld:
- class_count: 4
  name: Childpsychiatry Ai Context
  property_count: 11
  slug: childpsychiatry-ai-context
layout: provider
mcp_servers:
- description: Hosted, unauthenticated streamable-HTTP MCP server for the Psychiatry for Children editorial microsite (clinician-reviewed pediatric psychiatry articles, sponsored by Emora Health). Six read-only tool
  name: Psychiatry for Children MCP server
  slug: psychiatry-for-children
modified: '2026-11-03'
name: Psychiatry for Children
nav: Providers
network: true
overview: 'Psychiatry for Children publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Articles API and MCP API. Tagged areas include Company, Healthcare, Mental Health, Child Psychiatry, and Pediatrics.


  The Psychiatry for Children catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Psychiatry for Children''s developer surface includes engineering blog, support, and 29 more developer resources.'
plans:
- name: Psychiatry for Children Plans Pricing
  plan_count: 0
  slug: childpsychiatry-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Psychiatry for Children Rate Limits
  slug: childpsychiatry-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Psychiatry for Children API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: childpsychiatry-ai-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 8.7
    discoverability: 85.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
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
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/childpsychiatry-ai/childpsychiatry-ai-2026-12-08T195929.png
security:
- kind: authentication
  name: Psychiatry for Children Authentication
  slug: childpsychiatry-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Psychiatry for Children Domain Security
  slug: childpsychiatry-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: browse-the-corpus
  slug: childpsychiatry-ai-browse-the-corpus
  url: https://artifacts.apis.io/childpsychiatry-ai/skills/childpsychiatry-ai-browse-the-corpus.md
- name: crisis-routing
  slug: childpsychiatry-ai-crisis-routing
  url: https://artifacts.apis.io/childpsychiatry-ai/skills/childpsychiatry-ai-crisis-routing.md
- name: find-and-read-an-article
  slug: childpsychiatry-ai-find-and-read-an-article
  url: https://artifacts.apis.io/childpsychiatry-ai/skills/childpsychiatry-ai-find-and-read-an-article.md
slug: childpsychiatry-ai
tags:
- Company
- Healthcare
- Mental Health
- Child Psychiatry
- Pediatrics
- Telehealth
- Health Content
- MCP
website: https://childpsychiatry.ai/
---
