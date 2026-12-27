---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Chinaready Agentic Access
  operation_count: 5
  slug: chinaready-co-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) with three read-only tools documented in llms.txt (search, list_topics, get_article); open source at github.com/chinaready/mcp; no authentication required.
  name: Chinaready MCP Server
  slug: chinaready-mcp-server
- baseURL: https://chinaready.co
  baseurl_source: declared
  description: The Assistant API from Chinaready — 1 operation(s) for assistant.
  name: Chinaready Assistant API
  slug: chinaready-co-assistant-api
- baseURL: https://chinaready.co
  baseurl_source: declared
  description: The Contact API from Chinaready — 1 operation(s) for contact.
  name: Chinaready Contact API
  slug: chinaready-co-contact-api
- baseURL: https://chinaready.co
  baseurl_source: declared
  description: The Intake API from Chinaready — 1 operation(s) for intake.
  name: Chinaready Intake API
  slug: chinaready-co-intake-api
- baseURL: https://chinaready.co
  baseurl_source: declared
  description: The Search API from Chinaready — 2 operation(s) for search.
  name: Chinaready Search API
  slug: chinaready-co-search-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/chinaready-co/agentic-access/chinaready-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chinaready-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chinaready-co/rate-limits/chinaready-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chinaready-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chinaready-co/rules/chinaready-co-rules.yml
  title: ''
  type: Spectral
  url: rules/chinaready-co-rules.yml
- group: agent
  href: https://artifacts.apis.io/chinaready-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chinaready-co/conventions/chinaready-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chinaready-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chinaready-co/authentication/chinaready-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chinaready-co-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://chinaready.co/api/status.json
- group: design
  href: https://artifacts.apis.io/chinaready-co/lifecycle/chinaready-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chinaready-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chinaready-co/errors/chinaready-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chinaready-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chinaready-co/conformance/chinaready-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chinaready-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/chinaready-co/overlays/chinaready-co-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chinaready-co-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chinaready-co/llms/chinaready-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinaready-co-llms.txt
- group: other
  href: https://artifacts.apis.io/chinaready-co/a2a/chinaready-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chinaready-co-a2a.yml
- group: build
  href: https://artifacts.apis.io/chinaready-co/mcp/chinaready-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chinaready-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chinaready-co/mcp/chinaready-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chinaready-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chinaready-co/well-known/chinaready-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chinaready-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/chinaready-co/hosts/chinaready-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinaready-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/chinaready-co/integrations/chinaready-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chinaready-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chinaready-co/vendors/chinaready-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chinaready-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chinaready-co/security/chinaready-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinaready-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chinaready.co/
- group: docs
  title: ''
  type: Documentation
  url: https://chinaready.co/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://chinaready.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chinaready/
- group: operate
  title: ''
  type: Support
  url: https://chinaready.atlassian.net/servicedesk/customer/portal/1
- group: operate
  title: ''
  type: Contact
  url: https://chinaready.co/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://chinaready.co/faq/
- group: company
  title: ''
  type: About
  url: https://chinaready.co/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chinaready.co/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chinaready.co/legal/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chinaready.co/llms.txt
- group: other
  title: ''
  type: RSSFeed
  url: https://chinaready.co/blog/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chinareadyco/
- group: other
  title: ''
  type: X
  url: https://x.com/chinareadyco
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@chinaready-co
- group: commercial
  href: https://artifacts.apis.io/chinaready-co/terms/chinaready-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chinaready-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chinaready-co/privacy/chinaready-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chinaready-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chinaready-co/eligibility/chinaready-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chinaready-co-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chinaready.co/.well-known/agent-skills/index.json
created: '2026-11-03'
description: Chinaready (operated by Beijing DevOps Technology Company Limited, 北京德武奥普斯科技有限公司) is a China market-entry and product-readiness partner for foreign digital products and global software companies. It offers an evidence-led China Readiness Assessment, China Access Acceleration for offshore websites, SaaS and APIs, Mainland China product hosting and proxying, and mobile app distribution across China's app stores, with engineering delivery and ICP/PSB compliance coordination. It publishes public APIs, an MCP server, network diagnostics and China reachability research.
image: https://chinaready.co/images/og-default.png
layout: provider
mcp_servers:
- description: Official remote MCP server for chinaready.co (Streamable HTTP, stateless, no authentication). Read-only search and reading tools over Chinaready's China market-entry guides, services and FAQ. Open sou
  name: Chinaready MCP Server
  slug: chinaready-mcp-server
modified: '2026-11-03'
name: Chinaready
nav: Providers
network: true
overview: 'Chinaready publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Assistant API, Contact API, Intake API, and 2 more. Tagged areas include Company, China, Market-Entry, Content Delivery, and Hosting.


  The Chinaready catalog on APIs.io includes 1 Spectral governance ruleset.


  Chinaready''s developer surface includes authentication, documentation, engineering blog, support, FAQ, YouTube channel, and 33 more developer resources.'
plans:
- name: Chinaready Plans Pricing
  plan_count: 0
  slug: chinaready-co-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Chinaready Rate Limits
  slug: chinaready-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Chinaready API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: chinaready-co-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.79
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 49.0
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chinaready-co/chinaready-co-2026-12-08T195940.png
security:
- kind: authentication
  name: Chinaready Authentication
  slug: chinaready-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chinaready Domain Security
  slug: chinaready-co-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: research-china-market-entry
  slug: chinaready-co-research-china-market-entry
  url: https://artifacts.apis.io/chinaready-co/skills/chinaready-co-research-china-market-entry.md
- name: submit-readiness-intake
  slug: chinaready-co-submit-readiness-intake
  url: https://artifacts.apis.io/chinaready-co/skills/chinaready-co-submit-readiness-intake.md
slug: chinaready-co
tags:
- Company
- China
- Market-Entry
- Content Delivery
- Hosting
- Compliance
- Mobile App Distribution
- Network Diagnostics
- MCP
website: https://chinaready.co/
---
