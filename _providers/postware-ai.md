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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 0
  name: Postware Agentic Access
  operation_count: 369
  slug: postware-ai-agentic-access
  summary_line: 369 operations · 182 acting
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server for a Postware workspace, signed in with OAuth, exposing post_* tools to describe the schema and query, create, update, upsert, delete, batch, search, import and expo
  name: Postware MCP Server
  slug: postware-mcp
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Account API from Postware, for account.
  name: Postware Account API
  slug: postware-ai-account-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Audience API from Postware, for audience.
  name: Postware Audience API
  slug: postware-ai-audience-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Audience member API from Postware, for audience member.
  name: Postware Audience member API
  slug: postware-ai-audience-member-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Auth API from Postware, for auth.
  name: Postware Auth API
  slug: postware-ai-auth-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Bank transaction API from Postware, for bank transaction.
  name: Postware Bank transaction API
  slug: postware-ai-bank-transaction-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Campaign API from Postware, for campaign.
  name: Postware Campaign API
  slug: postware-ai-campaign-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Collection API from Postware, for collection.
  name: Postware Collection API
  slug: postware-ai-collection-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Consent API from Postware, for consent.
  name: Postware Consent API
  slug: postware-ai-consent-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Customer API from Postware, for customer.
  name: Postware Customer API
  slug: postware-ai-customer-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Deal API from Postware, for deal.
  name: Postware Deal API
  slug: postware-ai-deal-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Document API from Postware, for document.
  name: Postware Document API
  slug: postware-ai-document-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Enrollment API from Postware, for enrollment.
  name: Postware Enrollment API
  slug: postware-ai-enrollment-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Event API from Postware, for event.
  name: Postware Event API
  slug: postware-ai-event-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Events API from Postware, for events.
  name: Postware Events API
  slug: postware-ai-events-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Expense API from Postware, for expense.
  name: Postware Expense API
  slug: postware-ai-expense-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The File API from Postware, for file.
  name: Postware File API
  slug: postware-ai-file-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Files API from Postware, for files.
  name: Postware Files API
  slug: postware-ai-files-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Fulfillment API from Postware, for fulfillment.
  name: Postware Fulfillment API
  slug: postware-ai-fulfillment-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Identity API from Postware, for identity.
  name: Postware Identity API
  slug: postware-ai-identity-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Import run API from Postware, for import run.
  name: Postware Import run API
  slug: postware-ai-import-run-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Imports and exports API from Postware, for imports and exports.
  name: Postware Imports and exports API
  slug: postware-ai-imports-and-exports-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Invoice API from Postware, for invoice.
  name: Postware Invoice API
  slug: postware-ai-invoice-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Journal entry API from Postware, for journal entry.
  name: Postware Journal entry API
  slug: postware-ai-journal-entry-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Member API from Postware, for member.
  name: Postware Member API
  slug: postware-ai-member-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Message API from Postware, for message.
  name: Postware Message API
  slug: postware-ai-message-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Note API from Postware, for note.
  name: Postware Note API
  slug: postware-ai-note-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Operational API from Postware, for operational.
  name: Postware Operational API
  slug: postware-ai-operational-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Order API from Postware, for order.
  name: Postware Order API
  slug: postware-ai-order-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Organization API from Postware, for organization.
  name: Postware Organization API
  slug: postware-ai-organization-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Payment API from Postware, for payment.
  name: Postware Payment API
  slug: postware-ai-payment-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Person API from Postware, for person.
  name: Postware Person API
  slug: postware-ai-person-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Pipeline API from Postware, for pipeline.
  name: Postware Pipeline API
  slug: postware-ai-pipeline-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Policy API from Postware, for policy.
  name: Postware Policy API
  slug: postware-ai-policy-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Price API from Postware, for price.
  name: Postware Price API
  slug: postware-ai-price-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Product API from Postware, for product.
  name: Postware Product API
  slug: postware-ai-product-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Project API from Postware, for project.
  name: Postware Project API
  slug: postware-ai-project-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Records API from Postware, for records.
  name: Postware Records API
  slug: postware-ai-records-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Return API from Postware, for return.
  name: Postware Return API
  slug: postware-ai-return-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Schema API from Postware, for schema.
  name: Postware Schema API
  slug: postware-ai-schema-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Sequence API from Postware, for sequence.
  name: Postware Sequence API
  slug: postware-ai-sequence-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Share API from Postware, for share.
  name: Postware Share API
  slug: postware-ai-share-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Stock level API from Postware, for stock level.
  name: Postware Stock level API
  slug: postware-ai-stock-level-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Subscription API from Postware, for subscription.
  name: Postware Subscription API
  slug: postware-ai-subscription-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Tag API from Postware, for tag.
  name: Postware Tag API
  slug: postware-ai-tag-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Task API from Postware, for task.
  name: Postware Task API
  slug: postware-ai-task-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Tax rate API from Postware, for tax rate.
  name: Postware Tax rate API
  slug: postware-ai-tax-rate-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Team API from Postware, for team.
  name: Postware Team API
  slug: postware-ai-team-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Ticket API from Postware, for ticket.
  name: Postware Ticket API
  slug: postware-ai-ticket-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The User API from Postware, for user.
  name: Postware User API
  slug: postware-ai-user-api
- baseURL: https://api.postware.ai/w/{ws}
  baseurl_source: declared
  description: The Workspace API from Postware, for workspace.
  name: Postware Workspace API
  slug: postware-ai-workspace-api
artifact_total: 69
common:
- group: design
  href: https://artifacts.apis.io/postware-ai/asyncapi/postware-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postware-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/postware-ai/agentic-access/postware-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postware-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postware-ai/rate-limits/postware-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postware-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postware-ai/plans/postware-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postware-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/rules/postware-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/postware-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/json-ld/postware-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postware-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/postware-ai/vocabulary/postware-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postware-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postware-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/data-model/postware-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postware-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postware-ai/changelog/postware-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postware-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/conventions/postware-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postware-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/conventions/postware-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postware-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/lifecycle/postware-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postware-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/errors/postware-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postware-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postware-ai/conformance/postware-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postware-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postware-ai/llms/postware-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postware-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/postware-ai/mcp/postware-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/postware-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postware-ai/mcp/postware-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postware-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postware-ai/well-known/postware-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postware-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postware-ai/hosts/postware-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postware-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/postware-ai/integrations/postware-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postware-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postware-ai/vendors/postware-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postware-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/postware-ai/packages/postware-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/postware-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/postware-ai/packages/postware-ai-packages.yml
  title: ''
  type: Packages
  url: packages/postware-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/postware-ai/authentication/postware-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postware-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://postware.ai/
- group: auth
  href: https://artifacts.apis.io/postware-ai/security/postware-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postware-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://postware.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://postware.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://postware.ai/docs/start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postware-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/postware-ai/postware
- group: commercial
  title: ''
  type: Pricing
  url: https://postware.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://postware.ai/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postware.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postware.ai/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postware.ai/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://postware.ai/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://postware.ai/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://postware.ai/legal/privacy
created: '2026-12-24'
description: 'Postware is an open-source (Apache-2.0) business database for AI agents, run by Stealthmode LLC: standard business data models for CRM, support, billing, accounting, orders, marketing and content, served per workspace over a hosted HTTP API and a remote MCP server, with an agent skill that teaches assistants to read and write the records correctly. Workspaces can be started without an account and are priced by successful call with no seats or monthly fee.'
image: https://postware.ai/opengraph-image?82e85ef89f20f7d1
json_schemas:
- name: Campaign
  property_count: 32
  slug: postware-ai-campaign
- name: Invoice
  property_count: 38
  slug: postware-ai-invoice
- name: Order
  property_count: 34
  slug: postware-ai-order
- name: Subscription
  property_count: 27
  slug: postware-ai-subscription
- name: User
  property_count: 30
  slug: postware-ai-user
- name: Workspace
  property_count: 21
  slug: postware-ai-workspace
jsonld:
- class_count: 68
  name: Postware Ai Context
  property_count: 266
  slug: postware-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.postware.ai requiring OAuth; 11 tools listed.
  name: Postware MCP Server
  slug: postware-mcp-server
modified: '2026-12-24'
name: Postware
nav: Providers
network: true
overview: 'Postware publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Account API, Audience API, Audience member API, and 48 more. Tagged areas include Company, Business Data, CRM, Billing, and MCP.


  The Postware catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postware''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: Postware Plans Pricing
  plan_count: 3
  slug: postware-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 6
  name: Postware Rate Limits
  slug: postware-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Postware API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 6
  slug: postware-ai-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 50
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Postware Authentication
  slug: postware-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Postware Domain Security
  slug: postware-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: postware-ai-add-company-contact-customer
  slug: postware-ai-add-company-contact-customer
  url: https://artifacts.apis.io/postware-ai/skills/postware-ai-add-company-contact-customer.md
- name: postware-ai-issue-invoice-record-payment
  slug: postware-ai-issue-invoice-record-payment
  url: https://artifacts.apis.io/postware-ai/skills/postware-ai-issue-invoice-record-payment.md
- name: postware-ai-move-deal-through-pipeline
  slug: postware-ai-move-deal-through-pipeline
  url: https://artifacts.apis.io/postware-ai/skills/postware-ai-move-deal-through-pipeline.md
- name: postware
  slug: postware-ai-postware-provider-skill
  url: https://artifacts.apis.io/postware-ai/skills/postware-ai-postware-provider-skill.md
slug: postware-ai
tags:
- Company
- Business Data
- CRM
- Billing
- MCP
- AI Agents
- Open Source
- Database
website: https://postware.ai/
---
