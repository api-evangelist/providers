---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: PageAudit Agentic Access
  operation_count: 38
  slug: pageaudit-agentic-access
  summary_line: 38 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 0
  description: The Apis.json API from PageAudit — 1 operation(s) for apis.json.
  name: PageAudit Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that APIs.io harvests?
  phrasing_ops: 1
  slug: pageaudit-apis-json-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Audit API from PageAudit — 1 operation(s) for audit.
  name: PageAudit Audit API
  phrasing_intents:
  - id: audit_url
    intent: Audit a URL and get the full report
    question: How do I audit a page and get its full report in one call?
  phrasing_ops: 1
  slug: pageaudit-audit-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Audits API from PageAudit — 3 operation(s) for audits.
  name: PageAudit Audits API
  phrasing_intents:
  - id: get_audit
    intent: Read an audit report without re-auditing
    question: Can I read an audit report again without re-scraping the page?
  - id: get_patch
    intent: Get the consolidated patch for an audit
    question: Can I get the consolidated patch of an audit to paste into my site?
  - id: post_api_audits_by_id_share
    intent: Publish an audit under a share slug
    question: How do I publish an audit so others can view it?
  - id: delete_api_audits_by_id_share
    intent: Revoke an audit's share slug
    question: How do I stop sharing an audit?
  phrasing_ops: 4
  slug: pageaudit-audits-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Auth API from PageAudit — 4 operation(s) for auth.
  name: PageAudit Auth API
  phrasing_intents:
  - id: post_api_auth_start
    intent: Send a sign-in code by email
    question: How do I get a six-digit code to sign in to PageAudit?
  - id: post_api_auth_verify
    intent: Exchange a sign-in code for a session
    question: How do I confirm the code I received by email to start a session?
  - id: post_api_auth_claim
    intent: Move a guest's audits to a signed-in account
    question: Can I claim a guest's audits and tabs after signing in?
  - id: post_api_auth_logout
    intent: End the current session
    question: How do I sign out of my PageAudit session?
  phrasing_ops: 4
  slug: pageaudit-auth-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Badge API from PageAudit — 2 operation(s) for badge.
  name: PageAudit Badge API
  phrasing_intents:
  - id: get_badge
    intent: Get a score badge's markdown for a README
    question: What score does the badge show for my project?
  - id: get_badge_by_slug_svg
    intent: Get the SVG score badge
    question: How do I get the coloured badge image for my README?
  phrasing_ops: 2
  slug: pageaudit-badge-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 0
  description: The Billing API from PageAudit — 1 operation(s) for billing.
  name: PageAudit Billing API
  phrasing_intents:
  - id: billing
    intent: Check billing, trial and pricing
    question: How many tabs do I have left on my PageAudit trial?
  phrasing_ops: 1
  slug: pageaudit-billing-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Contact API from PageAudit — 1 operation(s) for contact.
  name: PageAudit Contact API
  phrasing_intents:
  - id: contact
    intent: Contact support
    question: How do I contact PageAudit support?
  phrasing_ops: 1
  slug: pageaudit-contact-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Credito API from PageAudit — 1 operation(s) for credito.
  name: PageAudit Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Buy prepaid credit
    question: How do I top up my prepaid credit balance?
  - id: get_api_credito
    intent: Check prepaid credit balance and statement
    question: How much prepaid credit do I have left?
  phrasing_ops: 2
  slug: pageaudit-credito-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 0
  description: The Gate API from PageAudit — 1 operation(s) for gate.
  name: PageAudit Gate API
  phrasing_intents:
  - id: get_api_gate
    intent: Check remaining free audits and Turnstile status
    question: How many free audits are left for my IP address?
  phrasing_ops: 1
  slug: pageaudit-gate-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Guest API from PageAudit — 1 operation(s) for guest.
  name: PageAudit Guest API
  phrasing_intents:
  - id: create_guest
    intent: Create a guest token for the tab workspace
    question: How do I get a pa_… token to access the tab workspace?
  phrasing_ops: 1
  slug: pageaudit-guest-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from PageAudit — 1 operation(s) for health.
  name: PageAudit Health API
  phrasing_intents:
  - id: health
    intent: Check the service liveness and deployed commit
    question: Is the PageAudit service up right now?
  phrasing_ops: 1
  slug: pageaudit-health-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Mcp API from PageAudit — 1 operation(s) for mcp.
  name: PageAudit MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Connect to the MCP server over HTTP
    question: How does an MCP client plug into the PageAudit tools server over HTTP?
  phrasing_ops: 1
  slug: pageaudit-mcp-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Me API from PageAudit — 1 operation(s) for me.
  name: PageAudit Me API
  phrasing_intents:
  - id: get_api_me
    intent: Get my account, audits and trial
    question: What is my PageAudit account and trial status?
  phrasing_ops: 1
  slug: pageaudit-me-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 1
  description: The Metrics API from PageAudit — 1 operation(s) for metrics.
  name: PageAudit Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get usage and audit metrics
    question: How many audits has PageAudit run in the last 7 days?
  phrasing_ops: 1
  slug: pageaudit-metrics-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Okf API from PageAudit — 1 operation(s) for okf.
  name: PageAudit Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Read an OKF bundle
    question: What does an Open Knowledge Format bundle contain?
  phrasing_ops: 1
  slug: pageaudit-okf-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 1
  description: The PageAudit API from PageAudit — 1 operation(s) for pageaudit.
  name: PageAudit Page Audit API
  phrasing_intents:
  - id: api_index
    intent: Browse the Page Audit API surface
    question: Which endpoints does Page Audit expose for technical SEO auditing?
  phrasing_ops: 1
  slug: pageaudit-pageaudit-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The R API from PageAudit — 1 operation(s) for r.
  name: PageAudit R API
  phrasing_intents:
  - id: get_r_by_slug
    intent: Read a shared report page
    question: How do I read a shared report page that is not indexed?
  phrasing_ops: 1
  slug: pageaudit-r-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Shared API from PageAudit — 1 operation(s) for shared.
  name: PageAudit Shared API
  phrasing_intents:
  - id: get_api_shared_by_slug
    intent: Get a shared SEO report by slug
    question: Can I read a shared SEO report without logging in?
  phrasing_ops: 1
  slug: pageaudit-shared-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 0
  description: The Tabs API from PageAudit — 3 operation(s) for tabs.
  name: PageAudit Tabs API
  phrasing_intents:
  - id: list_tabs
    intent: Open the whole workspace
    question: What does my PageAudit workspace look like right now?
  - id: create_tab
    intent: Open a tab for a URL
    question: How do I audit a new page?
  - id: get_api_tabs_by_id
    intent: Get one tab's full report
    question: What issues did a tab find?
  - id: patch_api_tabs_by_id
    intent: Rename a tab or focus it
    question: Can I rename a tab?
  - id: delete_api_tabs_by_id
    intent: Close a tab
    question: How do I close a tab?
  - id: run_tab
    intent: Re-audit a tab's URL
    question: How do I re-run an audit on a tab?
  phrasing_ops: 6
  slug: pageaudit-tabs-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  conformant_ops: 0
  description: The Tools API from PageAudit — 4 operation(s) for tools.
  name: PageAudit Tools API
  phrasing_intents:
  - id: list_tools
    intent: List the SEO micro-tools
    question: What SEO checks are available as micro-tools?
  - id: get_tool
    intent: Get one SEO micro-tool
    question: What does a particular SEO check look for and how is it described?
  - id: get_tools
    intent: Open the SEO tools hub
    question: Where is the index page of all SEO micro-tools?
  - id: get_tools_by_slug
    intent: Open one SEO tool's landing page
    question: How do I open the landing page of a single SEO check?
  phrasing_ops: 4
  slug: pageaudit-tools-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The Visit API from PageAudit — 1 operation(s) for visit.
  name: PageAudit Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Record a visit to a page
    question: How do I send a visit ping from my interface?
  phrasing_ops: 1
  slug: pageaudit-visit-api
- baseURL: https://pageaudit.online
  baseurl_source: spec
  description: The .well Known API from PageAudit — 1 operation(s) for .well known.
  name: PageAudit .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Discover the API catalog via .well-known
    question: How does an agent find the API catalog before loading the home page?
  phrasing_ops: 1
  slug: pageaudit-well-known-api
artifact_total: 49
common:
- group: commercial
  href: https://artifacts.apis.io/pageaudit/finops/pageaudit-finops.yml
  title: ''
  type: FinOps
  url: finops/pageaudit-finops.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/rules/pageaudit-rules.yml
  title: ''
  type: Spectral
  url: rules/pageaudit-rules.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/json-ld/pageaudit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pageaudit-context.jsonld
- group: design
  href: https://artifacts.apis.io/pageaudit/vocabulary/pageaudit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pageaudit-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/pageaudit/a2a/pageaudit-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pageaudit-a2a.yml
- group: other
  href: https://artifacts.apis.io/pageaudit/hosts/pageaudit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pageaudit-hosts.yml
- group: build
  href: https://artifacts.apis.io/pageaudit/integrations/pageaudit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pageaudit-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pageaudit.online/status
- group: operate
  title: Status (Statuspage v2 JSON)
  type: StatusPage
  url: https://pageaudit.online/api/v2/summary.json
- group: operate
  title: Status RSS
  type: StatusPage
  url: https://pageaudit.online/status.rss
- group: other
  title: ''
  type: APIsJSON
  url: https://pageaudit.online/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://pageaudit.online/guides
- group: docs
  title: ''
  type: APIReference
  url: https://pageaudit.online/changelog
- group: other
  href: https://artifacts.apis.io/pageaudit/capabilities/pageaudit-capability-edges.yml
  title: PageAudit Business Capability Map
  type: CapabilityMap
  url: capabilities/pageaudit-capability-edges.yml
- group: agent
  title: ''
  type: AgentSkill
  url: https://pageaudit.online/okf/index.md
- group: agent
  title: ''
  type: MCPServer
  url: https://pageaudit.online/mcp
- group: company
  title: ''
  type: Website
  url: https://pageaudit.online/
- group: build
  href: https://artifacts.apis.io/pageaudit/mcp/pageaudit-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pageaudit-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/pageaudit/security/pageaudit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pageaudit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://pageaudit.online/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pageaudit/security/pageaudit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pageaudit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pageaudit/agentic-access/pageaudit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pageaudit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pageaudit/authentication/pageaudit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pageaudit-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pageaudit/well-known/pageaudit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pageaudit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pageaudit/well-known/pageaudit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pageaudit-security.txt
- group: agent
  href: https://artifacts.apis.io/pageaudit/mcp/pageaudit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pageaudit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pageaudit/llms/pageaudit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pageaudit-llms.txt
- group: agent
  href: https://artifacts.apis.io/pageaudit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pageaudit/overlays/pageaudit-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pageaudit-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/pageaudit/conformance/pageaudit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pageaudit-conformance.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/errors/pageaudit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pageaudit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/lifecycle/pageaudit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pageaudit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/conventions/pageaudit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pageaudit-conventions.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/conventions/pageaudit-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pageaudit-conventions.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/components/pageaudit-components.yml
  title: ''
  type: Components
  url: components/pageaudit-components.yml
- group: design
  href: https://artifacts.apis.io/pageaudit/data-model/pageaudit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pageaudit-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/pageaudit/plans/pageaudit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pageaudit-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pageaudit.online/api/billing
- group: operate
  href: https://artifacts.apis.io/pageaudit/rate-limits/pageaudit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pageaudit-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pageaudit.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pageaudit.online/privacy
- group: commercial
  href: https://artifacts.apis.io/pageaudit/terms/pageaudit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pageaudit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pageaudit/privacy/pageaudit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pageaudit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pageaudit/eligibility/pageaudit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pageaudit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pageaudit/ai-preferences/pageaudit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pageaudit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pageaudit/data-license/pageaudit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pageaudit-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pageaudit.online/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pageaudit.online/.well-known/skills/index.json
created: '2026-09-05'
description: PageAudit is an agent‑first technical SEO platform that audits a website’s search appearance, preview sharing, and technical health. It automatically identifies issues, prioritizes fixes, and generates ready‑to‑apply patches for head tags, robots.txt, sitemaps, and other SEO‑critical elements. The service offers a full UI and a matching API for each UI screen, enabling developers to integrate SEO checks into CI/CD pipelines, monitoring tools, or custom dashboards. By providing detailed evidence, suggested changes, and automated correction prompts, PageAudit helps maintain optimal search visibility and site performance over time.
finops:
- has_sources: true
  method: derived
  name: PageAudit Finops
  primary_unit: tabs
  service_category: ''
  slug: pageaudit-finops
  template: false
image: https://pageaudit.online/icon.svg
json_schemas:
- name: Aba
  property_count: 7
  slug: pageaudit-aba
- name: AuditGravado
  property_count: 12
  slug: pageaudit-audit-gravado
- name: Audit
  property_count: 13
  slug: pageaudit-audit
- name: Badge
  property_count: 6
  slug: pageaudit-badge
- name: Billing
  property_count: 18
  slug: pageaudit-billing
- name: Compartilhamento
  property_count: 6
  slug: pageaudit-compartilhamento
- name: Conta
  property_count: 2
  slug: pageaudit-conta
- name: Ferramenta
  property_count: 11
  slug: pageaudit-ferramenta
- name: Gate
  property_count: 8
  slug: pageaudit-gate
- name: Metricas
  property_count: 10
  slug: pageaudit-metricas
- name: Ok
  property_count: 1
  slug: pageaudit-ok
- name: Patch
  property_count: 9
  slug: pageaudit-patch
- name: Trial
  property_count: 5
  slug: pageaudit-trial
- name: Workspace
  property_count: 7
  slug: pageaudit-workspace
jsonld:
- class_count: 26
  name: Pageaudit Context
  property_count: 139
  slug: pageaudit-context
layout: provider
mcp_servers:
- description: ''
  name: PageAudit MCP Server
  slug: mcp
modified: '2026-09-07'
name: PageAudit
nav: Providers
network: true
overview: 'PageAudit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Apis.json API, Audit API, Audits API, and 19 more. Tagged areas include Technical SEO, SEO auditing, Developer Tools, Agent-Native, and MCP.


  The PageAudit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PageAudit''s developer surface includes documentation, API reference, authentication, pricing, and 44 more developer resources.'
plans:
- name: PageAudit Plans Pricing
  plan_count: 3
  slug: pageaudit-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: PageAudit Rate Limits
  slug: pageaudit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: PageAudit API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: pageaudit-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.39
  coverage:
    artifact_dirs: 42
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 69.5
    developer_ergonomics: 29.7
    discoverability: 73.3
    operational_transparency: 47.6
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pageaudit/pageaudit-2026-10-11T112303.png
security:
- kind: authentication
  name: PageAudit Authentication
  slug: pageaudit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PageAudit Domain Security
  slug: pageaudit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PageAudit Vulnerability Disclosure
  slug: pageaudit-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: audit-a-page-and-apply-the-ready-made-patch
  slug: pageaudit-audit-and-patch
  url: https://artifacts.apis.io/pageaudit/skills/pageaudit-audit-and-patch.md
- name: share-a-report-and-embed-its-score-badge
  slug: pageaudit-share-and-badge
  url: https://artifacts.apis.io/pageaudit/skills/pageaudit-share-and-badge.md
- name: track-pages-over-time-with-the-tab-workspace
  slug: pageaudit-tab-workspace
  url: https://artifacts.apis.io/pageaudit/skills/pageaudit-tab-workspace.md
slug: pageaudit
tags:
- Technical SEO
- SEO auditing
- Developer Tools
- Agent-Native
- MCP
- x402
website: https://pageaudit.online/
---
