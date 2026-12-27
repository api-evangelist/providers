---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - https://onpage.dev/tools/og-checker
  - https://onpage.dev/mcp
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OnPage.dev Agentic Access
  operation_count: 1
  slug: onpage-dev-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Remote MCP server over streamable HTTP that lets an AI agent audit pages and sites, check AI visibility, write SEO fixes for the site's own framework or CMS, and measure the result. No account or key.
  name: OnPage.dev MCP Server
  slug: onpage-dev-mcp
- baseURL: https://onpage.dev
  baseurl_source: declared
  description: Share previews on social media and in chat apps.
  name: OnPage.dev Open Graph API
  slug: onpage-dev-open-graph-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/onpage-dev/agentic-access/onpage-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onpage-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/onpage-dev/rate-limits/onpage-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onpage-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onpage-dev/plans/onpage-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onpage-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/json-ld/onpage-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onpage-dev-context.jsonld
- group: agent
  href: https://artifacts.apis.io/onpage-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/data-model/onpage-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onpage-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/conventions/onpage-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onpage-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/lifecycle/onpage-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onpage-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/errors/onpage-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onpage-dev-problem-types.yml
- group: other
  href: https://artifacts.apis.io/onpage-dev/overlays/onpage-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onpage-dev-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/onpage-dev/integrations/onpage-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onpage-dev-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/rules/onpage-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/onpage-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/vocabulary/onpage-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onpage-dev-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/onpage-dev/changelog/onpage-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onpage-dev-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/seoonpage/seo-mcp-server/security/policy
- group: design
  href: https://artifacts.apis.io/onpage-dev/conformance/onpage-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onpage-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onpage-dev/llms/onpage-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onpage-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/onpage-dev/mcp/onpage-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onpage-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/onpage-dev/well-known/onpage-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onpage-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/onpage-dev/well-known/onpage-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onpage-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/onpage-dev/hosts/onpage-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onpage-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/onpage-dev/vendors/onpage-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onpage-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://onpage.dev/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://onpage.dev/tools/og-checker
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/seoonpage/seo-mcp-server
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seoonpage
- group: commercial
  title: ''
  type: Pricing
  url: https://onpage.dev/#agency
- group: other
  title: ''
  type: APICatalog
  url: https://onpage.dev/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://onpage.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://onpage.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://onpage.dev/mcp
- group: auth
  href: https://artifacts.apis.io/onpage-dev/security/onpage-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onpage-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onpage-dev/security/onpage-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onpage-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onpage.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onpage.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onpage.dev/terms
created: '2026-11-19'
description: OnPage.dev is a free SEO and AI-visibility scanner. It checks public web pages and whole sites for technical SEO issues, structured data, accessibility, AI crawler access and how easily AI assistants can read and quote a page, then writes the fixes and confirms they are live. It is available as a website, as a remote MCP server for Claude, ChatGPT, Cursor and other agents, and as a public REST API that checks Open Graph and X card tags. No account or API key is needed, and scanned page content is not stored.
image: https://onpage.dev/og/seo-ai-visibility-check.png
json_schemas:
- name: OpenGraphReport
  property_count: 7
  slug: onpage-dev-open-graph-report
jsonld:
- class_count: 7
  name: Onpage Dev Context
  property_count: 20
  slug: onpage-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at onpage.dev; 37 tools listed.
  name: OnPage.dev MCP Server
  slug: dev-onpage-onpage
modified: '2026-12-24'
name: OnPage.dev
nav: Providers
network: true
overview: 'OnPage.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Open Graph API, and 1 more. Tagged areas include SEO, Artificial Intelligence, Privacy-Focused, Open Graph, and MCP.


  The OnPage.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OnPage.dev''s developer surface includes changelog, documentation, API reference, pricing, getting-started guide, and 31 more developer resources.'
plans:
- name: OnPage.dev Plans Pricing
  plan_count: 2
  slug: onpage-dev-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: OnPage.dev Rate Limits
  slug: onpage-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OnPage.dev API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: onpage-dev-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 51.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.3
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: OnPage.dev Domain Security
  slug: onpage-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: OnPage.dev Vulnerability Disclosure
  slug: onpage-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ai-visibility
  slug: onpage-dev-ai-visibility
  url: https://artifacts.apis.io/onpage-dev/skills/onpage-dev-ai-visibility.md
- name: onpage-dev-check-share-preview
  slug: onpage-dev-check-share-preview
  url: https://artifacts.apis.io/onpage-dev/skills/onpage-dev-check-share-preview.md
- name: seo-fix-loop
  slug: onpage-dev-seo-fix-loop
  url: https://artifacts.apis.io/onpage-dev/skills/onpage-dev-seo-fix-loop.md
slug: onpage-dev
tags:
- SEO
- Artificial Intelligence
- Privacy-Focused
- Open Graph
- MCP
website: https://onpage.dev/
---
