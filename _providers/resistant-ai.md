---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Resistant AI Agentic Access
  operation_count: 19
  slug: resistant-ai-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.documents.resistant.ai
  baseurl_source: declared
  description: The Submission API from Resistant AI — 10 operation(s) for submission.
  name: Resistant AI Submission API
  slug: resistant-ai-submission-api
- baseURL: https://api.documents.resistant.ai
  baseurl_source: declared
  description: The Tenants API from Resistant AI — 4 operation(s) for tenants.
  name: Resistant AI Tenants API
  slug: resistant-ai-tenants-api
artifact_total: 15
asyncapis:
- description: ''
  name: Resistant Ai Documents Webhooks
  slug: resistant-ai-documents-webhooks
collections:
- collection_type: open
  name: Resistant Documents Submission API
  slug: open-resistant-ai-submission-api
- collection_type: open
  name: Resistant Documents Submission Tenants API
  slug: open-resistant-ai-tenants-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://resistant.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/resistant-ai/capabilities/resistant-ai-capability-edges.yml
  title: Resistant AI Business Capability Map
  type: CapabilityMap
  url: capabilities/resistant-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/resistant-ai/overlays/resistant-ai-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/resistant-ai-documents-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://resistant.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.resistant.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.resistant.ai
- group: docs
  title: ''
  type: APIReference
  url: https://developers.resistant.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.resistant.ai/getting-started/about
- group: start
  title: ''
  type: Quickstart
  url: https://developers.resistant.ai/getting-started/quickstart-api
- group: operate
  title: ''
  type: Support
  url: https://developers.resistant.ai/support/contact-support
- group: company
  title: ''
  type: Blog
  url: https://resistant.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resistant.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://resistantai.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.resistant.ai/
- group: auth
  href: https://artifacts.apis.io/resistant-ai/authentication/resistant-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resistant-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/resistant-ai/scopes/resistant-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/resistant-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/conventions/resistant-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resistant-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/errors/resistant-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resistant-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/lifecycle/resistant-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/resistant-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/resistant-ai/rate-limits/resistant-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resistant-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/asyncapi/resistant-ai-documents-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/resistant-ai-documents-webhooks.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/conformance/resistant-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resistant-ai-conformance.yml
- group: start
  href: https://artifacts.apis.io/resistant-ai/sandbox/resistant-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/resistant-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/components/resistant-ai-components.yml
  title: ''
  type: Components
  url: components/resistant-ai-components.yml
- group: design
  href: https://artifacts.apis.io/resistant-ai/data-model/resistant-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resistant-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/resistant-ai/mcp/resistant-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/resistant-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/resistant-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/resistant-ai/agentic-access/resistant-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resistant-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/resistant-ai/well-known/resistant-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resistant-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/resistant-ai/llms/resistant-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resistant-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/resistant-ai/security/resistant-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resistant-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/resistant-ai/privacy/resistant-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resistant-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resistant-ai/compliance/resistant-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/resistant-ai-compliance.yml
created: '2026-07-17'
description: Resistant AI protects financial-services organizations from fraud and financial crime with AI. Its Documents product detects fake, tampered, forged, and AI-generated documents (PDFs and images) in seconds, and its Transactions product layers 80+ AI models over existing transaction-monitoring systems for AML and fraud detection. The Resistant Documents API provides programmatic document forensics — fraud, quality, classification, content extraction, and Adaptive Decision — through an OAuth2 create/upload/poll workflow across regional cells, with polling, Amazon SQS, and Svix webhook result delivery, plus a Tenant Management API for provisioning tenants and applications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resistant-ai.png
layout: provider
modified: '2026-10-06'
name: Resistant AI
nav: Providers
network: true
overview: 'Resistant AI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Submission API and Tenants API. Tagged areas include Company, Artificial Intelligence, Fraud Prevention, Financial Crime, and Document Verification.


  The Resistant AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Resistant AI''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, authentication, and 26 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 0
  name: Resistant AI Rate Limits
  slug: resistant-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Resistant AI API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 3
  slug: resistant-ai-rules
scopes:
- name: Resistant AI Scopes
  scope_count: 2
  slug: resistant-ai-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.28
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/resistant-ai/resistant-ai-2026-08-17T081532.png
security:
- kind: authentication
  name: Resistant AI Authentication
  slug: resistant-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Resistant AI Domain Security
  slug: resistant-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Resistant AI Trust Center
  slug: resistant-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Run Adaptive Decision with webhook notification
  slug: resistant-ai-adaptive-decision-with-webhooks
  url: https://artifacts.apis.io/resistant-ai/skills/resistant-ai-adaptive-decision-with-webhooks.md
- name: Analyze a document for fraud
  slug: resistant-ai-analyze-document-for-fraud
  url: https://artifacts.apis.io/resistant-ai/skills/resistant-ai-analyze-document-for-fraud.md
- name: Provision a tenant and application
  slug: resistant-ai-provision-tenant-and-application
  url: https://artifacts.apis.io/resistant-ai/skills/resistant-ai-provision-tenant-and-application.md
slug: resistant-ai
tags:
- Company
- Artificial Intelligence
- Fraud Prevention
- Financial Crime
- Document Verification
- Document Forensics
- AML
- Identity Verification
- Fintech
- Machine Learning
website: https://resistant.ai
---
