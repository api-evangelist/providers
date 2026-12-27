---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: served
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
    pagination_ratio: false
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Soraban Agentic Access
  operation_count: 29
  slug: soraban-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: The firm's own users.
  name: Soraban Advisors API
  slug: soraban-advisors-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: The people a firm works with. A client owns one or more entities.
  name: Soraban Clients API
  slug: soraban-clients-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: Download links for extracted documents.
  name: Soraban Documents API
  slug: soraban-documents-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: 'The filing entities a client owns: individuals, partnerships, S-corps, and so on.'
  name: Soraban Entities API
  slug: soraban-entities-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: Which firm user holds which role on an entity.
  name: Soraban Entity firm roles API
  slug: soraban-entity-firm-roles-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: Free-form labels on an entity.
  name: Soraban Entity tags API
  slug: soraban-entity-tags-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: Attaching client users to an entity.
  name: Soraban Entity users API
  slug: soraban-entity-users-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: The roles a firm has defined.
  name: Soraban Firm roles API
  slug: soraban-firm-roles-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: 'Collect questionnaires: sending them, reading answers, and answering questions.'
  name: Soraban Questionnaires API
  slug: soraban-questionnaires-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: 'Deliver tax returns: staging, polling, and deleting.'
  name: Soraban Tax returns API
  slug: soraban-tax-returns-api
- baseURL: https://api.soraban.com
  baseurl_source: declared
  description: The Webhooks API from Soraban, for webhooks.
  name: Soraban Webhooks API
  slug: soraban-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Soraban Webhooks
  slug: soraban-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/soraban/agentic-access/soraban-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soraban-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/soraban/rate-limits/soraban-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soraban-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/soraban/rules/soraban-rules.yml
  title: ''
  type: Spectral
  url: rules/soraban-rules.yml
- group: design
  href: https://artifacts.apis.io/soraban/json-ld/soraban-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soraban-context.jsonld
- group: design
  href: https://artifacts.apis.io/soraban/vocabulary/soraban-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soraban-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soraban/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soraban/asyncapi/soraban-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/soraban-webhooks.yml
- group: design
  href: https://artifacts.apis.io/soraban/data-model/soraban-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soraban-data-model.yml
- group: design
  href: https://artifacts.apis.io/soraban/conventions/soraban-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soraban-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.soraban.com/
- group: auth
  href: https://artifacts.apis.io/soraban/security/soraban-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soraban-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/soraban/lifecycle/soraban-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/soraban-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.soraban.com/
- group: design
  href: https://artifacts.apis.io/soraban/lifecycle/soraban-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soraban-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soraban/errors/soraban-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soraban-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soraban/conformance/soraban-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soraban-conformance.yml
- group: other
  href: https://artifacts.apis.io/soraban/overlays/soraban-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/soraban-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/soraban/llms/soraban-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soraban-llms.txt
- group: agent
  href: https://artifacts.apis.io/soraban/well-known/soraban-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soraban-well-known.yml
- group: other
  href: https://artifacts.apis.io/soraban/hosts/soraban-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soraban-hosts.yml
- group: build
  href: https://artifacts.apis.io/soraban/integrations/soraban-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/soraban-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/soraban/vendors/soraban-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soraban-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.soraban.com/security
- group: auth
  href: https://artifacts.apis.io/soraban/authentication/soraban-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soraban-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soraban/security/soraban-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soraban-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soraban/security/soraban-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soraban-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soraban.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soraban.com/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.soraban.com/reference
- group: company
  title: ''
  type: Blog
  url: https://www.soraban.com/perspective
- group: start
  title: ''
  type: Login
  url: https://app.soraban.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soraban.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soraban.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.soraban.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Soraban
created: '2026-12-23'
description: Soraban is an AI-powered tax workflow platform for accounting firms, acting as an execution layer for 1040s, 1065s, 1120s, 1120-S and 1041s across client intake, return preparation and delivery. Its products cover client intake and document collection (Collect), review-ready workpapers (Prepare), data extraction into UltraTax, Lacerte, Drake and CCH Axcess (Connect), and IRS 8879 e-signature plus payment (Deliver). The Soraban API lets a firm manage clients, entities, tags, firm role assignments, questionnaires, documents and tax return delivery with bearer API keys, and subscribe to webhooks when any of it changes. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/6a075cbcffef33f861f0f1b8/6a28ab7901fc1b6e28e51f72_soraban.com-OG.jpg
json_schemas:
- name: ClientCreateRequest
  property_count: 21
  slug: soraban-client-create-request
- name: Client
  property_count: 19
  slug: soraban-client
- name: Entity
  property_count: 22
  slug: soraban-entity
- name: QuestionnaireDetail
  property_count: 10
  slug: soraban-questionnaire-detail
- name: QuestionnaireSummary
  property_count: 32
  slug: soraban-questionnaire-summary
- name: TaxReturn
  property_count: 34
  slug: soraban-tax-return
jsonld:
- class_count: 22
  name: Soraban Context
  property_count: 133
  slug: soraban-context
layout: provider
modified: '2026-12-23'
name: Soraban
nav: Providers
network: true
overview: 'Soraban publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Advisors API, Clients API, Documents API, and 8 more. Tagged areas include Company, Tax, Accounting, Tax Preparation, and Workflow Automation.


  The Soraban catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Soraban''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 30 more developer resources.'
plans:
- name: Soraban Plans Pricing
  plan_count: 0
  slug: soraban-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Soraban Rate Limits
  slug: soraban-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Soraban API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 14
  slug: soraban-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Soraban Authentication
  slug: soraban-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Soraban Domain Security
  slug: soraban-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Soraban Vulnerability Disclosure
  slug: soraban-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Soraban Trust Center
  slug: soraban-trust-center
  summary_line: SOC 2 Type II, NIST 800-63 (IAL2 identity verification for IRS 8879 e-signatures), IRS Publication 1345
skill_count: 3
skills:
- name: soraban-deliver-tax-return
  slug: soraban-deliver-tax-return
  url: https://artifacts.apis.io/soraban/skills/soraban-deliver-tax-return.md
- name: soraban-onboard-client
  slug: soraban-onboard-client
  url: https://artifacts.apis.io/soraban/skills/soraban-onboard-client.md
- name: soraban-send-questionnaire
  slug: soraban-send-questionnaire
  url: https://artifacts.apis.io/soraban/skills/soraban-send-questionnaire.md
slug: soraban
tags:
- Company
- Tax
- Accounting
- Tax Preparation
- Workflow Automation
- Webhook
- Artificial Intelligence
- Document Management
- Fintech
website: https://www.soraban.com
---
