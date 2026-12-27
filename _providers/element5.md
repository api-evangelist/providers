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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Element5 Agentic Access
  operation_count: 8
  slug: element5-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.e5.ai
  baseurl_source: declared
  description: Authorization related APIs
  name: Element5 Authorization API
  slug: element5-authorization-api
- baseURL: https://api.e5.ai
  baseurl_source: declared
  description: Eligibility related APIs
  name: Element5 Eligibility API
  slug: element5-eligibility-api
- baseURL: https://api.e5.ai
  baseurl_source: declared
  description: Object Store related APIs
  name: Element5 Object Store API
  slug: element5-object-store-api
- baseURL: https://api.e5.ai
  baseurl_source: declared
  description: Generic E5 Task related APIs and Webhooks
  name: Element5 Automation API
  slug: element5-automation-api
arazzos:
- description: Upload a supporting file object, submit a prior-authorization request, then poll status.
  name: Element5 — Upload document and submit authorization
  slug: element5-submit-authorization
- description: Submit an eligibility request and poll until the task succeeds or fails.
  name: Element5 — Verify eligibility and await result
  slug: element5-verify-eligibility
artifact_total: 16
asyncapis:
- description: ''
  name: Element5 Webhooks
  slug: element5-webhooks
collections:
- collection_type: open
  name: Element5 Authorization API
  slug: open-element5-authorization-api
- collection_type: open
  name: Element5 Authorization Eligibility API
  slug: open-element5-eligibility-api
- collection_type: open
  name: Element5 Authorization Object Store API
  slug: open-element5-object-store-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.e5.ai/news
- group: other
  href: https://artifacts.apis.io/element5/capabilities/element5-capability-edges.yml
  title: Element5 Business Capability Map
  type: CapabilityMap
  url: capabilities/element5-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/element5/agentic-access/element5-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/element5-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/element5/security/element5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/element5-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/element5/authentication/element5-authentication.yml
  title: ''
  type: Authentication
  url: authentication/element5-authentication.yml
- group: design
  href: https://artifacts.apis.io/element5/conventions/element5-conventions.yml
  title: ''
  type: Conventions
  url: conventions/element5-conventions.yml
- group: design
  href: https://artifacts.apis.io/element5/errors/element5-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/element5-problem-types.yml
- group: design
  href: https://artifacts.apis.io/element5/lifecycle/element5-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/element5-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/element5/conformance/element5-conformance.yml
  title: ''
  type: Conformance
  url: conformance/element5-conformance.yml
- group: design
  href: https://artifacts.apis.io/element5/asyncapi/element5-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/element5-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/element5/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/element5/mcp/element5-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/element5-mcp.yml
- group: agent
  href: https://artifacts.apis.io/element5/llms/element5-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/element5-llms.txt
- group: other
  href: https://artifacts.apis.io/element5/overlays/element5-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/element5-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/element5/sandbox/element5-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/element5-sandbox.yml
- group: design
  href: https://artifacts.apis.io/element5/data-model/element5-data-model.yml
  title: ''
  type: DataModel
  url: data-model/element5-data-model.yml
- group: design
  href: https://artifacts.apis.io/element5/arazzo/element5-verify-eligibility.yml
  title: Verify eligibility and await result
  type: Arazzo
  url: arazzo/element5-verify-eligibility.yml
- group: design
  href: https://artifacts.apis.io/element5/arazzo/element5-submit-authorization.yml
  title: Upload document and submit authorization
  type: Arazzo
  url: arazzo/element5-submit-authorization.yml
- group: company
  title: ''
  type: Website
  url: https://www.e5.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-doc.e5.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.e5.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.e5.ai/
- group: start
  title: ''
  type: Login
  url: https://app.e5.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.e5.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:apisupport@e5.ai
- group: auth
  title: ''
  type: Compliance
  url: https://www.e5.ai/security
- group: other
  href: https://artifacts.apis.io/element5/privacy/element5-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/element5-privacy-policy.yml
created: '2026-07-17'
description: Element5 is a post-acute healthcare workflow automation platform that uses coordinated AI agents (Neos) to automate revenue cycle management (RCM) and back-office operations for home health, hospice, and palliative care providers. Its platform automates eligibility and benefit verification, prior authorization submission, claims processing, denials management, remittance and collections, and audit/compliance workflows, escalating only exceptions to human agents. Element5 exposes a public workflow API (Element5 API v2.2.0) protected by API keys that lets clients submit authorization and eligibility requests, process X12 270/271 eligibility transactions, upload and fetch file objects, and monitor long-running tasks via polling or webhook callbacks. The company is backed by Insight Partners and serves the post-acute care sector.
image: https://cdn.prod.website-files.com/658c60c4ff902effa2174f77/668c43e2bfb9956a2995b419_e5-logo-gradient.png
layout: provider
modified: '2026-10-06'
name: Element5
nav: Providers
network: true
overview: 'Element5 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authorization API, Eligibility API, Object Store API, and 1 more. Tagged areas include Company, Healthcare, Revenue Cycle Management, Post-Acute Care, and Workflow Automation.


  The Element5 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Element5''s developer surface includes engineering blog, authentication, sandbox, documentation, API reference, support, and 21 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Element5 API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: element5-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 69.2
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/element5/element5-2026-07-25T213120.png
security:
- kind: authentication
  name: Element5 Authentication
  slug: element5-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Element5 Domain Security
  slug: element5-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Submit a prior authorization with Element5
  slug: element5-submit-authorization
  url: https://artifacts.apis.io/element5/skills/element5-submit-authorization.md
- name: Verify patient eligibility with Element5
  slug: element5-verify-eligibility
  url: https://artifacts.apis.io/element5/skills/element5-verify-eligibility.md
slug: element5
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Post-Acute Care
- Workflow Automation
- Eligibility Verification
- Prior Authorization
- Claims Processing
- Webhook
- Artificial Intelligence
website: https://www.e5.ai/
---
