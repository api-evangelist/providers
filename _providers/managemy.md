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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Managemy Agentic Access
  operation_count: 89
  slug: managemy-agentic-access
  summary_line: 89 operations · 54 acting
api_count: 1
apis:
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Action log: the record of what was done to which entity, by whom and through which application.'
  name: Managemy Action Log API
  slug: managemy-actionlog-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Agencies: create, read, update and delete agencies, assign agents (workspace users) to them, arrange agents into a hierarchy within an agency, and arrange agencies into parent and child agencies. An a'
  name: Managemy Agency API
  slug: managemy-agency-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'App: check that the API is up, and clear its cache.'
  name: Managemy App API
  slug: managemy-app-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Claims: create, read, update and delete claims. A claim is identified by its Public ID or by its reference.'
  name: Managemy Claim API
  slug: managemy-claim-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Configuration: the products, workflows, forms, theme packages and reference values an integration needs to build its requests.'
  name: Managemy Config API
  slug: managemy-config-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Customers: create, read, update, invite, change the status of and delete customers. A customer is identified by its Public ID or by its reference (the insurer''s own customer reference).'
  name: Managemy Customer API
  slug: managemy-customer-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Customer amendments: requests to change a customer''s details, which go through the customer amendment workflow. An amendment is identified by its Public ID or by its reference.'
  name: Managemy Customer Amend API
  slug: managemy-customeramend-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Documents: list, download, upload, update and delete the documents of policies, quotes, claims and amendments, and upload files to document repositories. Files can be uploaded directly through CloudFr'
  name: Managemy Document API
  slug: managemy-document-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Files: get download links for stored files.'
  name: Managemy File API
  slug: managemy-file-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Messages: list message templates, send a template''s message to customers or agents now, and schedule campaign messages. Campaign dates are UTC, as yyyy-MM-dd HH:mm.'
  name: Managemy Message API
  slug: managemy-message-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Payments: create, read, update and delete the payments of policies, claims, policy amendments and policy add-ons, which go through the payment workflow of the product they belong to. A payment is iden'
  name: Managemy Payment API
  slug: managemy-payment-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Policies: create, read, update and delete policies, which go through their product''s policy workflow, and give agents roles on them. A policy is identified by its Public ID or by its reference.'
  name: Managemy Policy API
  slug: managemy-policy-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Policy amendments: requests to change a policy, which go through the amendment workflow of the policy''s product. An amendment is identified by its Public ID or by its reference.'
  name: Managemy Policy Amend API
  slug: managemy-policyamend-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Quotes: create, read, update and delete quotes, which go through their product''s quote workflow. A quote is identified by its Public ID or by its reference.'
  name: Managemy Quote API
  slug: managemy-quote-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Tasks: create, read, update and delete tasks on policies, quotes, claims, policy amendments, policy add-ons, customers and workspace users. Each task follows its task type''s workflow. A task is identi'
  name: Managemy Task API
  slug: managemy-task-api
- baseURL: https://your-managemy-host/api
  baseurl_source: declared
  description: 'Workspace users: create, read, update, invite, change the status of and delete the agents and staff who use the workspace. A workspace user is identified by their Public ID or by their staff ID.'
  name: Managemy Workspace User API
  slug: managemy-workspaceuser-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/managemy/agentic-access/managemy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/managemy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/managemy/rules/managemy-rules.yml
  title: ''
  type: Spectral
  url: rules/managemy-rules.yml
- group: design
  href: https://artifacts.apis.io/managemy/json-ld/managemy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/managemy-context.jsonld
- group: design
  href: https://artifacts.apis.io/managemy/vocabulary/managemy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/managemy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/managemy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/managemy/data-model/managemy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/managemy-data-model.yml
- group: design
  href: https://artifacts.apis.io/managemy/errors/managemy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/managemy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/managemy/conformance/managemy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/managemy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/managemy/llms/managemy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/managemy-llms.txt
- group: auth
  href: https://artifacts.apis.io/managemy/well-known/managemy-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/managemy-api-security.txt
- group: agent
  href: https://artifacts.apis.io/managemy/well-known/managemy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/managemy-well-known.yml
- group: other
  href: https://artifacts.apis.io/managemy/hosts/managemy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/managemy-hosts.yml
- group: other
  href: https://artifacts.apis.io/managemy/vendors/managemy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/managemy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://managemy.com/privacy-and-cookie-notice?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://managemy.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://api.managemy.com/guides/deleting-data
- group: company
  title: ''
  type: Blog
  url: https://managemy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://api.managemy.com/guides/onboarding-customers
- group: docs
  title: ''
  type: APIReference
  url: https://api.managemy.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/managemy/authentication/managemy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/managemy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/managemy/security/managemy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/managemy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://managemy.com
created: '2026-12-15'
description: ManageMy provides carriers and brokers with a deep front‑end platform that streamlines workflows, enhances customer experiences, and drives business growth. The solution offers modules for policy administration, claims handling, sales, and service, all built on modern cloud technology. It targets insurance carriers across life, property‑casualty, and other lines, delivering integration capabilities, AI‑driven insights, and a customizable user interface. ManageMy aims to empower insurers to modernize legacy systems and improve operational efficiency.
json_schemas:
- name: CreateCampaignMessageCommand
  property_count: 11
  slug: managemy-create-campaign-message-command
- name: CreatePaymentBatchCommand
  property_count: 4
  slug: managemy-create-payment-batch-command
- name: DeleteEntityDocumentsCommand
  property_count: 6
  slug: managemy-delete-entity-documents-command
- name: GetCustomersQuery
  property_count: 24
  slug: managemy-get-customers-query
- name: UpdateCampaignMessageCommand
  property_count: 12
  slug: managemy-update-campaign-message-command
- name: UploadEntityDocumentsBatchCommand
  property_count: 5
  slug: managemy-upload-entity-documents-batch-command
jsonld:
- class_count: 120
  name: Managemy Context
  property_count: 209
  slug: managemy-context
layout: provider
modified: '2026-12-15'
name: Managemy
nav: Providers
network: true
overview: 'Managemy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Action Log API, Agency API, App API, and 13 more. Tagged areas include Insurance, Carrier, Software-as-a-Service, Analytics, and Marketing.


  The Managemy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Managemy''s developer surface includes documentation, engineering blog, getting-started guide, API reference, authentication, and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Managemy API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: managemy-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 16.6
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 43.6
    discoverability: 82.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Managemy Authentication
  slug: managemy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Managemy Domain Security
  slug: managemy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: managemy-add-list-download-delete-documents
  slug: managemy-add-list-download-delete-documents
  url: https://artifacts.apis.io/managemy/skills/managemy-add-list-download-delete-documents.md
- name: managemy-create-and-list-customers
  slug: managemy-create-and-list-customers
  url: https://artifacts.apis.io/managemy/skills/managemy-create-and-list-customers.md
- name: managemy-create-and-list-tasks
  slug: managemy-create-and-list-tasks
  url: https://artifacts.apis.io/managemy/skills/managemy-create-and-list-tasks.md
- name: managemy-payment-create-and-list
  slug: managemy-payment-create-and-list
  url: https://artifacts.apis.io/managemy/skills/managemy-payment-create-and-list.md
- name: managemy-schedule-and-list-campaign-message
  slug: managemy-schedule-and-list-campaign-message
  url: https://artifacts.apis.io/managemy/skills/managemy-schedule-and-list-campaign-message.md
slug: managemy
tags:
- Insurance
- Carrier
- Software-as-a-Service
- Analytics
- Marketing
- Customer Experience
website: https://managemy.com
---
