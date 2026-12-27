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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 2
  name: Formeo Agentic Access
  operation_count: 96
  slug: formeo-io-agentic-access
  summary_line: 96 operations · 58 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: 'Machine-readable docs: this spec and the form JSON Schema'
  name: Formeo Docs API
  slug: formeo-io-docs-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: Reusable records (a property, a person) that fill template fields bound to them. On the Pro and Enterprise plans.
  name: Formeo Document records API
  slug: formeo-io-document-records-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: 'Templates for generated documents (agreements, waivers, letters): rich text with merge fields, conditional clauses and signer roles. On the Pro and Enterprise plans.'
  name: Formeo Document templates API
  slug: formeo-io-document-templates-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: Documents generated from a template, their recipients and private links. On the Pro and Enterprise plans.
  name: Formeo Documents API
  slug: formeo-io-documents-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: Create, read, update, publish and delete forms
  name: Formeo Forms API
  slug: formeo-io-forms-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: Work without credentials
  name: Formeo Public API
  slug: formeo-io-public-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: Submit, list, export and delete answers
  name: Formeo Submissions API
  slug: formeo-io-submissions-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: 'Ready-made forms to start from: browse the built-in templates and your organization’s own by category, tag, language or search, preview one, and create a draft form from it. On Pro and Enterprise, sav'
  name: Formeo Templates API
  slug: formeo-io-templates-api
- baseURL: https://api.formeo.io/api
  baseurl_source: declared
  description: 'Signed HTTPS callbacks for submissions and form changes: manage endpoints here; the `webhooks` section describes each delivery'
  name: Formeo Webhooks API
  slug: formeo-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Formeo Io Webhooks
  slug: formeo-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/formeo-io/agentic-access/formeo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formeo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/formeo-io/rate-limits/formeo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formeo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formeo-io/plans/formeo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formeo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/rules/formeo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/formeo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/json-ld/formeo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formeo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/formeo-io/vocabulary/formeo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formeo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formeo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/asyncapi/formeo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formeo-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/data-model/formeo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formeo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/components/formeo-io-components.yml
  title: ''
  type: Components
  url: components/formeo-io-components.yml
- group: operate
  href: https://artifacts.apis.io/formeo-io/changelog/formeo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formeo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/conventions/formeo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/formeo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/lifecycle/formeo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/formeo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/errors/formeo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/formeo-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/errors/formeo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formeo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formeo-io/conformance/formeo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formeo-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/formeo-io/overlays/formeo-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/formeo-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/formeo-io/llms/formeo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formeo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/formeo-io/mcp/formeo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/formeo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/formeo-io/mcp/formeo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formeo-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/formeo-io/hosts/formeo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/formeo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/formeo-io/integrations/formeo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/formeo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/formeo-io/vendors/formeo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/formeo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/formeo-io/packages/formeo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/formeo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/formeo-io/packages/formeo-io-packages.yml
  title: ''
  type: Packages
  url: packages/formeo-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.formeo.io`
- group: auth
  href: https://artifacts.apis.io/formeo-io/authentication/formeo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formeo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formeo-io/security/formeo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formeo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formeo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://formeo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://formeo.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://formeo.io/docs/quickstart-curl
- group: operate
  title: ''
  type: Support
  url: https://formeo.io/help
- group: operate
  title: ''
  type: Contact
  url: https://formeo.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://formeo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://formeo.io/login
- group: start
  title: ''
  type: SignUp
  url: https://formeo.io/login?signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formeo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formeo.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Draggable
- group: agent
  title: ''
  type: LLMsTxt
  url: https://formeo.io/llms.txt
created: '2026-12-25'
description: Formeo is a hosted form builder and document e-signature platform from Draggable. Teams build forms by dragging fields into the editor, add conditional logic, publish and embed them, and collect submissions they search, export or route to Slack, Zapier, n8n or signed webhooks. On Pro and Enterprise plans, form answers fill document templates that are sent to recipients to sign. Developers and AI agents work with Formeo through a REST API with scoped organization API keys, a JavaScript/TypeScript SDK and an MCP server; the editor is built on the open-source formeo library.
image: https://formeo.io/og-image.png
json_schemas:
- name: Formeo form data
  property_count: 6
  slug: formeo-io-form
jsonld:
- class_count: 112
  name: Formeo Io Context
  property_count: 249
  slug: formeo-io-context
layout: provider
mcp_servers:
- description: 'Official Formeo MCP server (@draggable/formeo-mcp-server, MCP Registry io.formeo/mcp-server). It runs on your machine as a local (stdio) server started by the MCP client and calls the Formeo REST API '
  name: Formeo MCP Server
  slug: formeo-mcp-server
modified: '2026-12-25'
name: Formeo
nav: Providers
network: true
overview: 'Formeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Docs API, Document records API, Document templates API, and 6 more. Tagged areas include Company, Forms, Form Builder, E-Signature, and Documents.


  The Formeo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Formeo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: Formeo Plans Pricing
  plan_count: 3
  slug: formeo-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 14
  name: Formeo Rate Limits
  slug: formeo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Formeo API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 16
  slug: formeo-io-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.4
    developer_ergonomics: 62.2
    discoverability: 71.7
    operational_transparency: 54.8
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
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Formeo Authentication
  slug: formeo-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Formeo Domain Security
  slug: formeo-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: formeo-io-build-and-publish-form
  slug: formeo-io-build-and-publish-form
  url: https://artifacts.apis.io/formeo-io/skills/formeo-io-build-and-publish-form.md
- name: formeo-io-generate-and-send-document
  slug: formeo-io-generate-and-send-document
  url: https://artifacts.apis.io/formeo-io/skills/formeo-io-generate-and-send-document.md
- name: formeo-io-manage-webhooks
  slug: formeo-io-manage-webhooks
  url: https://artifacts.apis.io/formeo-io/skills/formeo-io-manage-webhooks.md
- name: formeo-io-search-and-export-submissions
  slug: formeo-io-search-and-export-submissions
  url: https://artifacts.apis.io/formeo-io/skills/formeo-io-search-and-export-submissions.md
slug: formeo-io
tags:
- Company
- Forms
- Form Builder
- E-Signature
- Documents
- Webhook
- No-Code
- Developer Tools
website: https://formeo.io/
---
