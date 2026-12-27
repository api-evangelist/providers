---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 16.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Emitrr Agentic Access
  operation_count: 26
  slug: emitrr-agentic-access
  summary_line: 26 operations · 19 acting
api_count: 1
apis:
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Actions API from Emitrr — 3 operation(s) for actions.
  name: Emitrr Actions API
  phrasing_intents:
  - id: postWorkflowsByWorkflowIdActions
    intent: Add a step to a workflow
    question: How do I add a delay or SMS step to a workflow?
  - id: deleteWorkflowsByWorkflowIdActionsByStepId
    intent: Delete a step from a workflow
    question: How do I remove a step from a workflow?
  - id: putWorkflowsByWorkflowIdActionsByStepId
    intent: Update a step in a workflow
    question: How do I change an existing step in a workflow?
  - id: postCustomApiTest
    intent: Test a custom API endpoint
    question: How do I sample the output of a custom API endpoint before using it?
  phrasing_ops: 4
  slug: emitrr-actions-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Branches API from Emitrr — 4 operation(s) for branches.
  name: Emitrr Branches API
  phrasing_intents:
  - id: postWorkflowsByWorkflowIdBranches
    intent: Create a branch in a workflow
    question: How do I add a new branch to a workflow?
  - id: deleteWorkflowsByWorkflowIdBranchesByStepId
    intent: Delete a branch
    question: How do I remove a branch from a workflow?
  - id: putWorkflowsByWorkflowIdBranchesByStepId
    intent: Update a branch's bot
    question: How do I change which bot runs a branch?
  - id: postWorkflowsByWorkflowIdBranchesByStepIdBranch
    intent: Add a path to a branch
    question: How do I add a new path to an existing branch?
  - id: deleteWorkflowsByWorkflowIdBranchesByStepIdBranchById
    intent: Delete a path from a branch
    question: How do I remove one path from a branch?
  - id: putWorkflowsByWorkflowIdBranchesByStepIdBranchById
    intent: Update a branch path
    question: How do I change the filter on an existing branch path?
  phrasing_ops: 6
  slug: emitrr-branches-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Core API from Emitrr — 1 operation(s) for core.
  name: Emitrr Core API
  phrasing_intents:
  - id: getRoot
    intent: Check the service health
    question: Is the Emitrr service up and responding?
  phrasing_ops: 1
  slug: emitrr-core-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Filters API from Emitrr — 1 operation(s) for filters.
  name: Emitrr Filters API
  phrasing_intents:
  - id: getFilterMeta
    intent: Get filter metadata
    question: Which filter objects and operators can I use?
  phrasing_ops: 1
  slug: emitrr-filters-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Health API from Emitrr — 1 operation(s) for health.
  name: Emitrr Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the health of the Emitrr Workflows service
    question: Is the Emitrr Workflows service up and responding?
  phrasing_ops: 1
  slug: emitrr-health-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Triggers API from Emitrr — 2 operation(s) for triggers.
  name: Emitrr Triggers API
  phrasing_intents:
  - id: postWorkflowsByWorkflowIdTriggers
    intent: Create a trigger on a workflow
    question: How do I add a trigger to a workflow?
  - id: putWorkflowsByWorkflowIdTriggersByStepId
    intent: Update a trigger on a workflow
    question: How do I change an existing trigger on a workflow?
  phrasing_ops: 2
  slug: emitrr-triggers-api
- baseURL: https://dev-workflows-manager.emitrr.com
  baseurl_source: declared
  description: The Workflows API from Emitrr — 8 operation(s) for workflows.
  name: Emitrr Workflows API
  phrasing_intents:
  - id: postWorkflowsByTemplates
    intent: Create default workflows from templates
    question: How do I generate the default reminders and reviews workflows for a team bot?
  - id: postWorkflows
    intent: Create a custom workflow
    question: How do I create a new workflow for a team bot?
  - id: getWorkflows
    intent: List workflows for a team bot
    question: What workflows exist for a given team bot?
  - id: deleteWorkflowsById
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: getWorkflowsById
    intent: Get a workflow
    question: What settings does one workflow have?
  - id: putWorkflowsById
    intent: Update a workflow
    question: How do I rename an existing workflow?
  - id: postWorkflowsByIdDuplicate
    intent: Duplicate a workflow
    question: How do I copy an existing workflow to start a new one?
  - id: putWorkflowsByIdPublish
    intent: Publish a workflow
    question: How do I publish a workflow so it runs?
  phrasing_ops: 11
  slug: emitrr-workflows-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/emitrr/agentic-access/emitrr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emitrr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/emitrr/rules/emitrr-rules.yml
  title: ''
  type: Spectral
  url: rules/emitrr-rules.yml
- group: design
  href: https://artifacts.apis.io/emitrr/vocabulary/emitrr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emitrr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emitrr/conformance/emitrr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emitrr-conformance.yml
- group: other
  href: https://artifacts.apis.io/emitrr/hosts/emitrr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emitrr-hosts.yml
- group: other
  href: https://artifacts.apis.io/emitrr/vendors/emitrr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emitrr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emitrr.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://emitrr.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emitrr.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://emitrr.com/blog/
- group: auth
  href: https://artifacts.apis.io/emitrr/security/emitrr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emitrr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emitrr.com/
- group: commercial
  href: https://artifacts.apis.io/emitrr/terms/emitrr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emitrr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emitrr/privacy/emitrr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emitrr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emitrr/eligibility/emitrr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emitrr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/emitrr/data-license/emitrr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emitrr-data-license.yml
created: '2026-10-28'
description: Emitrr provides AI-powered communication tools for healthcare and other businesses, offering services such as texting, webchat, reviews, team messaging, VoIP phones, cloud faxing, AI agents, local numbers, online scheduling, digital forms, and more. Their platform aims to streamline patient engagement, improve operational efficiency, and enable 24/7 virtual assistance across various specialties.
image: https://emitrr.com/wp-content/uploads/2021/08/customer_journey-min.png
layout: provider
modified: '2026-10-28'
name: Emitrr
nav: Providers
network: true
overview: 'Emitrr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Actions API, Branches API, Core API, and 4 more. Tagged areas include Healthcare, Artificial Intelligence, Communications, Messaging, and Software-as-a-Service.


  The Emitrr catalog on APIs.io includes 1 Spectral governance ruleset.


  Emitrr''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Emitrr API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: emitrr-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.27
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 42.5
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emitrr/emitrr-2026-11-03T131454.png
security:
- kind: domain-security
  name: Emitrr Domain Security
  slug: emitrr-domain-security
  summary_line: TLSv1.2 · DMARC
slug: emitrr
tags:
- Healthcare
- Artificial Intelligence
- Communications
- Messaging
- Software-as-a-Service
website: https://emitrr.com/
---
