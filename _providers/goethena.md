---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Ethena Agentic Access
  operation_count: 17
  slug: goethena-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.goethena.com
  baseurl_source: declared
  description: Learner training campaign information and operations.
  name: Goethena Learner Training Campaigns API
  phrasing_intents:
  - id: getLearnerTrainingCampaigns
    intent: List learner training campaigns
    question: Which learners are enrolled in a particular training campaign?
  - id: getLearnerTrainingCampaignById
    intent: Get a learner training campaign
    question: How do I look up one learner training campaign by id?
  phrasing_ops: 2
  slug: goethena-learner-training-campaigns-api
- baseURL: https://api.goethena.com
  baseurl_source: declared
  description: Learner training module information and operations.
  name: Goethena Learner Training Modules API
  phrasing_intents:
  - id: getLearnerTrainingModules
    intent: List learner training modules
    question: Which training modules has a learner completed?
  - id: getLearnerTrainingModuleById
    intent: Get a learner training module
    question: What are the details of one training module?
  phrasing_ops: 2
  slug: goethena-learner-training-modules-api
- baseURL: https://api.goethena.com
  baseurl_source: declared
  description: Learner information and operations.
  name: Goethena Learners API
  phrasing_intents:
  - id: getLearners
    intent: List learners
    question: Which learners are enrolled in a training campaign?
  - id: createLearner
    intent: Create a learner
    question: How do I add a new learner to the training platform?
  - id: getLearnerById
    intent: Get a learner
    question: What details are stored for a specific learner?
  - id: patchLearnerById
    intent: Update a learner
    question: How do I deactivate a learner's account?
  - id: deleteLearnerById
    intent: Delete a learner
    question: Is deleting a learner account permanent?
  phrasing_ops: 5
  slug: goethena-learners-api
- baseURL: https://api.goethena.com
  baseurl_source: declared
  description: Training campaign information and operations.
  name: Goethena Training Campaigns API
  phrasing_intents:
  - id: getTrainingCampaigns
    intent: List training campaigns
    question: Which training campaigns are available to learners?
  - id: getTrainingCampaignById
    intent: Get a training campaign
    question: What are the details of one training campaign?
  phrasing_ops: 2
  slug: goethena-training-campaigns-api
- baseURL: https://api.goethena.com
  baseurl_source: declared
  description: Webhooks are not enabled by default, please work with your sales representative to have them enabled if you need them. Once you have access, webhooks can be managed through the API. Currently, only th
  name: Goethena Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for learner training events?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send learner training completion events to my own endpoint?
  - id: getWebhookById
    intent: Get a webhook
    question: What URL and type does a particular webhook have?
  - id: patchWebhookById
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhookById
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  - id: triggerWebhookById
    intent: Trigger a webhook manually
    question: Can I fire a webhook without the event that normally triggers it?
  phrasing_ops: 6
  slug: goethena-webhooks-api
artifact_total: 22
asyncapis:
- description: AsyncAPI description of Ethena's webhook event surface, generated by the API Evangelist enrichment pipeline from the Ethena OpenAPI 3.1 webhooks object (openapi/goethena-openapi-original.yml). Webhook
  name: Ethena Webhooks
  slug: goethena-events-asyncapi
- description: ''
  name: Goethena Webhooks
  slug: goethena-webhooks
collections:
- collection_type: open
  name: Ethena Learner Training Campaigns API
  slug: open-goethena-learner-training-campaigns-api
- collection_type: open
  name: Ethena Learner Training Campaigns Learner Training Modules API
  slug: open-goethena-learner-training-modules-api
- collection_type: open
  name: Ethena Learner Training Campaigns Learners API
  slug: open-goethena-learners-api
- collection_type: open
  name: Ethena Learner Training Campaigns API
  slug: open-goethena-training-campaigns-api
- collection_type: open
  name: Ethena Learner Training Campaigns Webhooks API
  slug: open-goethena-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/goethena/agentic-access/goethena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goethena-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/goethena/finops/goethena-finops.yml
  title: ''
  type: FinOps
  url: finops/goethena-finops.yml
- group: design
  href: https://artifacts.apis.io/goethena/rules/goethena-rules.yml
  title: ''
  type: Spectral
  url: rules/goethena-rules.yml
- group: design
  href: https://artifacts.apis.io/goethena/vocabulary/goethena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goethena-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/goethena/lifecycle/goethena-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/goethena-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/goethena/hosts/goethena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goethena-hosts.yml
- group: build
  href: https://artifacts.apis.io/goethena/integrations/goethena-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/goethena-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/goethena/vendors/goethena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goethena-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.goethena.com/about-us-archive/press/
- group: commercial
  href: https://artifacts.apis.io/goethena/plans/goethena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goethena-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.goethena.com/blog/categories/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.goethena.com/blog/categories/articles/feed/
- group: other
  href: https://artifacts.apis.io/goethena/capabilities/goethena-capability-edges.yml
  title: Goethena Business Capability Map
  type: CapabilityMap
  url: capabilities/goethena-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/goethena/overlays/goethena-ethena-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goethena-ethena-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/goethena/security/goethena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goethena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goethena.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.goethena.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.goethena.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.goethena.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.goethena.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.goethena.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goethena
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goethena.com/pricing-plans/
- group: start
  title: ''
  type: Login
  url: https://api.goethena.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.goethena.com/platform/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.goethena.com/legal-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goethena.com/legal/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/goethena/llms/goethena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goethena-llms.txt
- group: agent
  href: https://artifacts.apis.io/goethena/well-known/goethena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goethena-well-known.yml
- group: agent
  href: https://artifacts.apis.io/goethena/mcp/goethena-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goethena-mcp.yml
- group: auth
  href: https://artifacts.apis.io/goethena/authentication/goethena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goethena-authentication.yml
- group: design
  href: https://artifacts.apis.io/goethena/conventions/goethena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goethena-conventions.yml
- group: design
  href: https://artifacts.apis.io/goethena/errors/goethena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goethena-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goethena/lifecycle/goethena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goethena-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goethena.com
- group: operate
  href: https://artifacts.apis.io/goethena/changelog/goethena-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goethena-changelog.yml
- group: design
  href: https://artifacts.apis.io/goethena/conformance/goethena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goethena-conformance.yml
- group: design
  href: https://artifacts.apis.io/goethena/data-model/goethena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goethena-data-model.yml
- group: design
  href: https://artifacts.apis.io/goethena/asyncapi/goethena-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goethena-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/goethena/asyncapi/goethena-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/goethena-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/goethena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.goethena.com/hc/en-us/articles/28796851013773-Ethena-s-API
- group: company
  title: ''
  type: Website
  url: https://www.goethena.com
- group: commercial
  href: https://artifacts.apis.io/goethena/terms/goethena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goethena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goethena/privacy/goethena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goethena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goethena/eligibility/goethena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goethena-eligibility.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation pages at https://api.goethena.com/docs/ are JavaScript‑rendered and did not yield a machine‑readable OpenAPI spec.
  evidence:
  - status: 301
    url: https://api.goethena.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Ethena (goethena.com) is an AI-powered compliance training and ethics platform used by 2,000+ organizations to run harassment prevention, code of conduct, data privacy, anti-bribery, and regulatory compliance programs across their workforce. Its Agentic Compliance product line pairs AI agents (Training, Disclosure, Policy, and Third-Party Risk) with a 200+ course library, an employee ethics hotline, HR case management, assignment automation, and reporting — with a human always approving what the agents draft. Ethena exposes a REST API (api.goethena.com) for managing learners, training campaigns, learner training campaigns and modules, and webhooks, so customers can sync roster and training-completion data with their HRIS and downstream systems. Backed by Felicis.
finops:
- has_sources: true
  method: derived
  name: Ethena Finops
  primary_unit: subscription
  service_category: ''
  slug: goethena-finops
  template: false
image: https://www.goethena.com/wp-content/uploads/2025/12/Ethenas-Featured-Image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.goethena.com over HTTP.
  name: Ethena MCP Server
  slug: goethena-wordpress
modified: '2026-10-06'
name: Ethena
nav: Providers
network: true
overview: 'Ethena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Goethena Learner Training Campaigns API, Goethena Learner Training Modules API, Goethena Learners API, and 2 more. Tagged areas include Company, Compliance, Training, Human Resources, and Ethics.


  The Ethena catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Ethena''s developer surface includes engineering blog, documentation, API reference, support, pricing, signup flow, authentication, and 39 more developer resources.'
plans:
- name: Ethena Plans Pricing
  plan_count: 2
  slug: goethena-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ethena API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 2
  slug: goethena-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 18.4
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.44
  coverage:
    artifact_dirs: 43
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goethena/goethena-2026-07-25T220018.png
security:
- kind: authentication
  name: Ethena Authentication
  slug: goethena-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ethena Domain Security
  slug: goethena-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: manage-learners
  slug: goethena-manage-learners
  url: https://artifacts.apis.io/goethena/skills/goethena-manage-learners.md
- name: manage-webhooks
  slug: goethena-manage-webhooks
  url: https://artifacts.apis.io/goethena/skills/goethena-manage-webhooks.md
- name: track-training-completion
  slug: goethena-track-training-completion
  url: https://artifacts.apis.io/goethena/skills/goethena-track-training-completion.md
slug: goethena
tags:
- Company
- Compliance
- Training
- Human Resources
- Ethics
- LMS
- AI Agents
- Governance
- Workforce
- Governance Risk and Compliance
- Workflows
- Webhook
website: https://www.goethena.com
---
