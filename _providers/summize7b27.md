---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Summize Agentic Access
  operation_count: 96
  slug: summize7b27-agentic-access
  summary_line: 96 operations · 60 acting
api_count: 3
apis:
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: Retrieve the audit trail of user activity in your tenant.
  name: Summize Audit Events API
  slug: summize7b27-audit-events-api
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: Manage contract types and their associated clauses.
  name: Summize Clause Manager API
  slug: summize7b27-clause-manager-api
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: Download main documents, linked documents and attachments.
  name: Summize Documents API
  slug: summize7b27-documents-api
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: 'Post-signature: manage repository folders and subfolders.'
  name: Summize Repository API
  slug: summize7b27-repository-api
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: 'Pre-signature: multi-step workflows for creating, reviewing, and managing contracts.'
  name: Summize Requests API
  slug: summize7b27-requests-api
- baseURL: https://api-gateway.summize.com/api
  baseurl_source: declared
  description: List users in your tenant.
  name: Summize Users API
  slug: summize7b27-users-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/summize7b27/agentic-access/summize7b27-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/summize7b27-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/rules/summize7b27-rules.yml
  title: ''
  type: Spectral
  url: rules/summize7b27-rules.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/vocabulary/summize7b27-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/summize7b27-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/summize7b27/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/conventions/summize7b27-conventions.yml
  title: ''
  type: Conventions
  url: conventions/summize7b27-conventions.yml
- group: operate
  href: https://artifacts.apis.io/summize7b27/lifecycle/summize7b27-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/summize7b27-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/lifecycle/summize7b27-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/summize7b27-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/errors/summize7b27-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/summize7b27-problem-types.yml
- group: design
  href: https://artifacts.apis.io/summize7b27/conformance/summize7b27-conformance.yml
  title: ''
  type: Conformance
  url: conformance/summize7b27-conformance.yml
- group: other
  href: https://artifacts.apis.io/summize7b27/overlays/summize7b27-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/summize7b27-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/summize7b27/llms/summize7b27-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/summize7b27-llms.txt
- group: agent
  href: https://artifacts.apis.io/summize7b27/well-known/summize7b27-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/summize7b27-well-known.yml
- group: other
  href: https://artifacts.apis.io/summize7b27/hosts/summize7b27-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/summize7b27-hosts.yml
- group: build
  href: https://artifacts.apis.io/summize7b27/integrations/summize7b27-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/summize7b27-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/summize7b27/vendors/summize7b27-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/summize7b27-vendors.yml
- group: auth
  href: https://artifacts.apis.io/summize7b27/authentication/summize7b27-authentication.yml
  title: ''
  type: Authentication
  url: authentication/summize7b27-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.summize.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-portal.summize.com/
- group: build
  title: ''
  type: Postman
  url: https://api-portal.summize.com/apis-postman
- group: auth
  href: https://artifacts.apis.io/summize7b27/security/summize7b27-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/summize7b27-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/summize7b27/security/summize7b27-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summize7b27-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://app.summize.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.summize.com/integrations
- group: other
  title: ''
  type: Resources
  url: https://www.summize.com/resources
- group: company
  title: ''
  type: About
  url: https://www.summize.com/about
- group: other
  title: ''
  type: Leadership
  url: https://www.summize.com/our-team
- group: operate
  title: ''
  type: Contact
  url: https://www.summize.com/contact
- group: auth
  title: ''
  type: Security
  url: https://www.summize.com/security
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.summize.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.summize.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.summize.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://careers.summize.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/summizeltd
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@summize
created: '2026-12-22'
description: Summize (Summize Ltd) is a contract lifecycle management (CLM) software company founded in 2018, with offices in Manchester UK, Boston US and San Diego US. Its platform brings contract intelligence into the tools legal, sales and finance teams already use, with integrations for Microsoft Teams, Microsoft Word, Outlook, HubSpot and Claude for contract review, drafting, renewals and request management.
image: https://cdn.prod.website-files.com/6a1958cc5ca7d31863e99094/6a6072727435c0c78bdc2f08_open_graph_image.webp
layout: provider
modified: '2026-12-24'
name: Summize
nav: Providers
network: true
overview: 'Summize publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audit Events API, Clause Manager API, Documents API, and 3 more. Tagged areas include Company, Contract Lifecycle Management, Legal Tech, Contract Management, and Artificial Intelligence.


  The Summize catalog on APIs.io includes 1 Spectral governance ruleset.


  Summize''s developer surface includes authentication, YouTube channel, and 32 more developer resources.'
plans:
- name: Summize Plans Pricing
  plan_count: 0
  slug: summize7b27-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Summize Rate Limits
  slug: summize7b27-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Summize API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: summize7b27-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.18
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 44.6
    developer_ergonomics: 27.3
    discoverability: 91.1
    operational_transparency: 16.7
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
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Summize Authentication
  slug: summize7b27-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Summize Domain Security
  slug: summize7b27-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Summize Trust Center
  slug: summize7b27-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: summize7b27-create-folder
  slug: summize7b27-create-folder
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-create-folder.md
- name: summize7b27-create-request
  slug: summize7b27-create-request
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-create-request.md
- name: summize7b27-download-document-with-attachment
  slug: summize7b27-download-document-with-attachment
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-download-document-with-attachment.md
- name: search-contract-repository
  slug: summize7b27-search-contract-repository
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-search-contract-repository.md
- name: submit-ask-legal-request
  slug: summize7b27-submit-ask-legal-request
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-submit-ask-legal-request.md
- name: upload-contract-to-repository
  slug: summize7b27-upload-contract-to-repository
  url: https://artifacts.apis.io/summize7b27/skills/summize7b27-upload-contract-to-repository.md
slug: summize7b27
tags:
- Company
- Contract Lifecycle Management
- Legal Tech
- Contract Management
- Artificial Intelligence
- Software-as-a-Service
website: https://www.summize.com/
---
