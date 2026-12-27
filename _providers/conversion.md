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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Conversion Agentic Access
  operation_count: 29
  slug: conversion-agentic-access
  summary_line: 29 operations · 23 acting
api_count: 1
apis:
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Audiences API from Conversion — 1 operation(s) for audiences.
  name: Conversion Audiences API
  phrasing_intents:
  - id: addContactToAudience
    intent: Add a contact to a static audience
    question: How do I add a user to a static audience by email?
  - id: removeContactFromAudience
    intent: Remove a contact from a static audience
    question: How do I take a user out of a static audience without deleting them?
  phrasing_ops: 2
  slug: conversion-audiences-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Campaigns API from Conversion — 4 operation(s) for campaigns.
  name: Conversion Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List custom campaigns
    question: Which custom campaigns do I have set up?
  - id: getCampaign
    intent: Get a custom campaign
    question: What status progression does a campaign use?
  - id: addCampaignMember
    intent: Add a member to a campaign
    question: How do I add a single contact to a campaign by email?
  - id: batchAddCampaignMembers
    intent: Add many members to a campaign
    question: Can I add up to 200 contacts to a campaign in one request?
  phrasing_ops: 4
  slug: conversion-campaigns-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Contacts API from Conversion — 2 operation(s) for contacts.
  name: Conversion Contacts API
  phrasing_intents:
  - id: upsertContact
    intent: Create or update a contact
    question: How do I create a new contact or update an existing one?
  - id: getContact
    intent: Look up a contact by email
    question: How do I find a contact's details when I only have their email address?
  - id: batchUpsertContacts
    intent: Create or update many contacts at once
    question: Can I upsert a batch of contacts and add the successful ones to an audience?
  phrasing_ops: 3
  slug: conversion-contacts-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Custom Objects API from Conversion — 1 operation(s) for custom objects.
  name: Conversion Custom Objects API
  phrasing_intents:
  - id: batchUpsertCustomObjectRecords
    intent: Create or update custom object records in bulk
    question: How do I upsert up to 200 records of a custom object in one request?
  phrasing_ops: 1
  slug: conversion-custom-objects-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Events API from Conversion — 2 operation(s) for events.
  name: Conversion Events API
  phrasing_intents:
  - id: trackEvent
    intent: Record a custom event for a contact
    question: How do I record a custom event like an order completion for a user?
  - id: batchTrackEvents
    intent: Record up to 200 custom events at once
    question: Can I send many custom events in one request?
  phrasing_ops: 2
  slug: conversion-events-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Exports API from Conversion — 10 operation(s) for exports.
  name: Conversion Exports API
  phrasing_intents:
  - id: exportContacts
    intent: Export contacts
    question: How do I sync my contacts out of Conversion?
  - id: exportEmailEvents
    intent: Export email engagement events
    question: How do I export email opens and clicks?
  - id: exportCustomEvents
    intent: Export custom events
    question: How do I export custom events from a time range?
  - id: exportContactEvents
    intent: Export contact events
    question: How do I export email, page visit and form submission events?
  - id: exportCampaigns
    intent: Export campaigns
    question: How do I export all campaigns?
  - id: exportCampaignTypes
    intent: Export campaign types
    question: How do I export campaign types with their statuses?
  - id: exportWorkflows
    intent: Export workflows
    question: How do I export workflows?
  - id: exportAudiences
    intent: Export audiences
    question: How do I export audiences?
  phrasing_ops: 10
  slug: conversion-exports-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Fields API from Conversion — 2 operation(s) for fields.
  name: Conversion Fields API
  phrasing_intents:
  - id: listFields
    intent: List field definitions
    question: What fields are defined on a standard object?
  - id: createField
    intent: Create a field on an object
    question: How do I add a new field to a standard object?
  - id: createRelationshipField
    intent: Create a field linking two objects
    question: How do I create a field that links records from one object to another?
  phrasing_ops: 3
  slug: conversion-fields-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Forms API from Conversion — 2 operation(s) for forms.
  name: Conversion Forms API
  phrasing_intents:
  - id: listForms
    intent: List tracked forms
    question: Which Conversion-native forms are tracked and published?
  - id: getForm
    intent: Get a tracked form
    question: What fields and options does a tracked form have?
  phrasing_ops: 2
  slug: conversion-forms-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Full Delete API from Conversion — 1 operation(s) for full delete.
  name: Conversion Full Delete API
  phrasing_intents:
  - id: fullDelete
    intent: Permanently delete a contact and suppress identifiers
    question: How do I erase a customer's personal data for GDPR or CCPA?
  phrasing_ops: 1
  slug: conversion-full-delete-api
- baseURL: https://pub-api.conversion.ai/api
  baseurl_source: declared
  description: The Workflows API from Conversion — 1 operation(s) for workflows.
  name: Conversion Workflows API
  phrasing_intents:
  - id: triggerWorkflow
    intent: Trigger an API-triggered workflow
    question: How do I fire an API-triggered workflow for a contact?
  phrasing_ops: 1
  slug: conversion-workflows-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/conversion/capabilities/conversion-capability-edges.yml
  title: Conversion Business Capability Map
  type: CapabilityMap
  url: capabilities/conversion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/conversion/agentic-access/conversion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conversion-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/conversion/rules/conversion-rules.yml
  title: ''
  type: Spectral
  url: rules/conversion-rules.yml
- group: design
  href: https://artifacts.apis.io/conversion/json-ld/conversion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conversion-context.jsonld
- group: design
  href: https://artifacts.apis.io/conversion/vocabulary/conversion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conversion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/conversion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conversion/data-model/conversion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conversion-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conversion/changelog/conversion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conversion-changelog.yml
- group: start
  href: https://artifacts.apis.io/conversion/sandbox/conversion-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conversion-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://conversion.ai/security/
- group: auth
  href: https://artifacts.apis.io/conversion/authentication/conversion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conversion-authentication.yml
- group: design
  href: https://artifacts.apis.io/conversion/errors/conversion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conversion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conversion/conformance/conversion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conversion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conversion/llms/conversion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversion-llms.txt
- group: other
  href: https://artifacts.apis.io/conversion/a2a/conversion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/conversion-a2a.yml
- group: build
  href: https://artifacts.apis.io/conversion/mcp/conversion-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/conversion-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/conversion/mcp/conversion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conversion-mcp.yml
- group: auth
  href: https://artifacts.apis.io/conversion/well-known/conversion-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conversion-support-security.txt
- group: agent
  href: https://artifacts.apis.io/conversion/well-known/conversion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conversion-well-known.yml
- group: other
  href: https://artifacts.apis.io/conversion/hosts/conversion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conversion-hosts.yml
- group: other
  href: https://artifacts.apis.io/conversion/vendors/conversion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conversion-vendors.yml
- group: build
  href: https://artifacts.apis.io/conversion/packages/conversion-packages.yml
  title: ''
  type: SDKs
  url: packages/conversion-packages.yml
- group: build
  href: https://artifacts.apis.io/conversion/packages/conversion-packages.yml
  title: ''
  type: Packages
  url: packages/conversion-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://conversion.ai/integrations/webhook/
- group: operate
  title: ''
  type: Support
  url: https://support.conversion.ai/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conversion.ai/
- group: auth
  title: ''
  type: Security
  url: https://conversion.ai/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://conversion.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/conversion/security/conversion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conversion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conversion/security/conversion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conversion.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conversion.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.conversion.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conversion.ai/product-docs/introduction
- group: company
  title: ''
  type: Blog
  url: https://conversion.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://conversion.ai/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conversion.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conversion.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/conversion/terms/conversion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conversion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conversion/privacy/conversion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conversion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conversion/compliance/conversion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conversion-compliance.yml
- group: other
  href: https://artifacts.apis.io/conversion/eligibility/conversion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conversion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conversion/ai-preferences/conversion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conversion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conversion/data-license/conversion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conversion-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.conversion.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.conversion.ai/.well-known/skills/index.json
created: '2026-10-29'
description: Conversion is an AI‑native B2B marketing automation platform that replaces Marketo, Pardot, or HubSpot with AI agents and a complete platform for data, campaigns, and reporting. It offers features such as campaigns, automations, segmentation, email studio, landing pages, forms, lead scoring, Salesforce sync, and more, all built on a modern AI‑driven architecture.
image: https://conversion.ai/favicon.svg
json_schemas:
- name: ContactFields
  property_count: 0
  slug: conversion-contact-fields
- name: Contact
  property_count: 7
  slug: conversion-contact
- name: FieldSchema
  property_count: 7
  slug: conversion-field-schema
- name: RelationshipFieldReference
  property_count: 3
  slug: conversion-relationship-field-reference
- name: RelationshipFieldSide
  property_count: 4
  slug: conversion-relationship-field-side
- name: SubscriptionStatus
  property_count: 0
  slug: conversion-subscription-status
jsonld:
- class_count: 6
  name: Conversion Context
  property_count: 15
  slug: conversion-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.conversion.ai.
  name: Conversion MCP Server
  slug: conversion-mcp-yml
modified: '2026-10-29'
name: Conversion
nav: Providers
network: true
overview: 'Conversion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audiences API, Campaigns API, Contacts API, and 7 more. Tagged areas include Marketing, Automation, Artificial Intelligence, B2B, and Software-as-a-Service.


  The Conversion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conversion''s developer surface includes changelog, sandbox, authentication, support, documentation, API reference, getting-started guide, and 39 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Conversion API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 5
  slug: conversion-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.16
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/conversion/conversion-2026-11-03T125233.png
security:
- kind: authentication
  name: Conversion Authentication
  slug: conversion-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Conversion Domain Security
  slug: conversion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Conversion Trust Center
  slug: conversion-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: track-event
  slug: conversion-track-event
  url: https://artifacts.apis.io/conversion/skills/conversion-track-event.md
slug: conversion
tags:
- Marketing
- Automation
- Artificial Intelligence
- B2B
- Software-as-a-Service
- Platform
website: https://conversion.ai
---
