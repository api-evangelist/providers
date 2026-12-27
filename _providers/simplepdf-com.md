---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: partial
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
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SimplePDF Agentic Access
  operation_count: 12
  slug: simplepdf-com-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://your_company_identifier.simplepdf.com/api/v1
  baseurl_source: declared
  description: The Document API from SimplePDF — 2 operation(s) for document.
  name: SimplePDF Document API
  slug: simplepdf-com-document-api
- baseURL: https://your_company_identifier.simplepdf.com/api/v1
  baseurl_source: declared
  description: The Submission API from SimplePDF — 2 operation(s) for submission.
  name: SimplePDF Submission API
  slug: simplepdf-com-submission-api
- baseURL: https://your_company_identifier.simplepdf.com/api/v1
  baseurl_source: declared
  description: The Pre Fill API from SimplePDF — 3 operation(s) for pre fill.
  name: SimplePDF Pre Fill API
  slug: simplepdf-com-pre-fill-api
artifact_total: 15
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.simplepdf.com/
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/simplepdf-com/agentic-access/simplepdf-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplepdf-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/simplepdf-com/plans/simplepdf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplepdf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/rules/simplepdf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/simplepdf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/json-ld/simplepdf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplepdf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplepdf-com/vocabulary/simplepdf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplepdf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplepdf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/data-model/simplepdf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplepdf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/components/simplepdf-com-components.yml
  title: ''
  type: Components
  url: components/simplepdf-com-components.yml
- group: operate
  href: https://artifacts.apis.io/simplepdf-com/changelog/simplepdf-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplepdf-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/conventions/simplepdf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplepdf-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://simplepdf.com/security-policy.txt
- group: design
  href: https://artifacts.apis.io/simplepdf-com/lifecycle/simplepdf-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplepdf-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/errors/simplepdf-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplepdf-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/errors/simplepdf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplepdf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplepdf-com/conformance/simplepdf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplepdf-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/simplepdf-com/overlays/simplepdf-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simplepdf-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/simplepdf-com/llms/simplepdf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplepdf-com-llms.txt
- group: build
  href: https://artifacts.apis.io/simplepdf-com/mcp/simplepdf-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/simplepdf-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplepdf-com/mcp/simplepdf-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplepdf-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-security.txt
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepdf-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/simplepdf-com/well-known/simplepdf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplepdf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplepdf-com/hosts/simplepdf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplepdf-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplepdf-com/integrations/simplepdf-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/simplepdf-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simplepdf-com/vendors/simplepdf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplepdf-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplepdf-com/packages/simplepdf-com-packages.yml
  title: ''
  type: SDKs
  url: packages/simplepdf-com-packages.yml
- group: build
  href: https://artifacts.apis.io/simplepdf-com/packages/simplepdf-com-packages.yml
  title: ''
  type: Packages
  url: packages/simplepdf-com-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.simplepdf.com/editor
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/authentication/simplepdf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplepdf-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/security/simplepdf-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simplepdf-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/security/simplepdf-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplepdf-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplepdf-com/security/simplepdf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplepdf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplepdf.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simplepdf.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://simplepdf.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/SimplePDF/simplepdf-embed/blob/main/documentation/IFRAME.md
- group: start
  title: ''
  type: GettingStarted
  url: https://simplepdf.com/editor
- group: operate
  title: ''
  type: Support
  url: https://simplepdf.com/help
- group: operate
  title: ''
  type: Contact
  url: https://simplepdf.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://simplepdf.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SimplePDF
- group: commercial
  title: ''
  type: Pricing
  url: https://simplepdf.com/pricing
- group: start
  title: ''
  type: Login
  url: https://simplepdf.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplepdf.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplepdf.com/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://simplepdf.com/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/simple_pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplepdf
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@simplePDFcom
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/n6M8jb5GEP
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/simplepdf/simplepdf-embed
created: '2026-11-25'
description: SimplePDF is a browser-based PDF editor and embeddable PDF SDK. Individuals can edit, fill, annotate and sign PDFs online for free with no account, no watermarks and no uploads (documents stay on the device), while companies embed the editor into their websites or apps with one line of code (iframe/React), collect form submissions, receive webhooks, and automate PDF workflows through the SimplePDF REST API and MCP server. It is positioned as HIPAA-friendly and GDPR compliant.
image: https://cdn.simplepdf.com/simple-pdf/assets/meta/simplepdf-online-pdf-editor.jpg
jsonld:
- class_count: 9
  name: Simplepdf Com Context
  property_count: 1
  slug: simplepdf-com-context
layout: provider
mcp_servers:
- description: 'SimplePDF''s official remote MCP server (Premium plan). The provider documents it as streamable HTTP at https://simplepdf.com/mcp, with "one tool per REST operation, plus a prefill workflow prompt and '
  name: SimplePDF MCP Server
  slug: simplepdf-mcp-server
modified: '2026-11-25'
name: SimplePDF
nav: Providers
network: true
overview: 'SimplePDF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Document API, Submission API, and Pre Fill API. Tagged areas include Company, PDF, Document Editing, E-Signature, and Forms.


  The SimplePDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimplePDF''s developer surface includes changelog, engineering blog, authentication, API reference, documentation, getting-started guide, support, and 49 more developer resources.'
plans:
- name: SimplePDF Plans Pricing
  plan_count: 5
  slug: simplepdf-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: SimplePDF Rate Limits
  slug: simplepdf-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SimplePDF API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: simplepdf-com-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.81
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SimplePDF Authentication
  slug: simplepdf-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SimplePDF Domain Security
  slug: simplepdf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimplePDF Vulnerability Disclosure
  slug: simplepdf-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SimplePDF Trust Center
  slug: simplepdf-com-trust-center
  summary_line: HIPAA, GDPR
skill_count: 2
skills:
- name: prefill-a-pdf-for-human-review
  slug: simplepdf-com-prefill-a-pdf-for-human-review
  url: https://artifacts.apis.io/simplepdf-com/skills/simplepdf-com-prefill-a-pdf-for-human-review.md
- name: read-form-submissions
  slug: simplepdf-com-read-form-submissions
  url: https://artifacts.apis.io/simplepdf-com/skills/simplepdf-com-read-form-submissions.md
slug: simplepdf-com
tags:
- Company
- PDF
- Document Editing
- E-Signature
- Forms
- Embedded SDK
- Webhook
- MCP
website: https://simplepdf.com/
---
