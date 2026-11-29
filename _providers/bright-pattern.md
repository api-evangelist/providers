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
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 80
  human_in_the_loop: 1
  name: Bright Pattern Agentic Access
  operation_count: 139
  slug: bright-pattern-agentic-access
  summary_line: 139 operations · 80 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: The OAuth 2.0 Client Credentials Grant is used to authenticate clients of this API. The authenticated user is checked for having appropriate privileges to perform the requested operation. The complete
  name: Bright Pattern Authentication API
  slug: bright-pattern-authentication-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: The Calling List API from Bright Pattern — 8 operation(s) for calling list.
  name: Bright Pattern Calling List API
  slug: bright-pattern-calling-list-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: The Campaigns API from Bright Pattern — 27 operation(s) for campaigns.
  name: Bright Pattern Campaigns API
  slug: bright-pattern-campaigns-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: Bright Pattern's List Management API makes it easy to manage the contents of Do Not Call (DNC) lists with bulk delete, add, and replace actions. The API methods described in this section fully support
  name: Bright Pattern DNC Lists API
  slug: bright-pattern-dnc-lists-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: The Do Not Call List API from Bright Pattern — 4 operation(s) for do not call list.
  name: Bright Pattern Do Not Call List API
  slug: bright-pattern-do-not-call-list-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: 'Bright Pattern''s List Management API provides the ability to manage Link Groups so several campaigns can be linked together. When processing all records of one campaign is finished, the next campaign '
  name: Bright Pattern Link Groups API
  slug: bright-pattern-link-groups-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: 'Bright Pattern''s List Management API streamlines the creation and deletion of lists and formats and provides a convenient way to manage list records. Note: Performing operations on lists requires the '
  name: Bright Pattern Lists API
  slug: bright-pattern-lists-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Methods API from Bright Pattern — 32 operation(s) for methods.
  name: Bright Pattern Methods API
  slug: bright-pattern-methods-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: These methods are used to extract individual segments of multichannel call recordings (i.e., recordings where voice of each paricipating party is recorded into a separate audio file). The Get Multicha
  name: Bright Pattern Multichannel Call Recordings API
  slug: bright-pattern-multichannel-call-recordings-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: 'With the https://:tenant/configapi/v2/phone endpoint you can: Get a list of all contact center users with their extensions and DID numbers Get a list of all access numbers with thier current assignmen'
  name: Bright Pattern Phones API
  slug: bright-pattern-phones-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: These methods enable retrieval of regular voice recordings (i.e., recordings where voices of all participating parties are recorded in the same audio file) and the related call metadata. Both audio fi
  name: Bright Pattern Regular Call Recordings API
  slug: bright-pattern-regular-call-recordings-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: These methods enable sending of SMS and MMS messages and checking the delivery status. The response parameters are explained below. Response parameters Parameter Description tenant_id Unique identifie
  name: Bright Pattern SMS/MMS Messaging API
  slug: bright-pattern-sms-mms-messaging-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: The following methods allow tasks within Bright Pattern Contact Center to be queued, canceled, updated, and queried.
  name: Bright Pattern Task Routing API
  slug: bright-pattern-task-routing-api
- baseURL: https://{tenant}.brightpattern.com/configapi/v2
  baseurl_source: declared
  description: 'With the https://:tenant_url/configapi/v2/user endpoint you can: Create new users and define most of their attributes Update existing users Check and clear user lockout state Manage agents'' skills Del'
  name: Bright Pattern Users API
  slug: bright-pattern-users-api
artifact_total: 40
collections:
- collection_type: open
  name: Bright Pattern Authentication API
  slug: open-bright-pattern-authentication-api
- collection_type: open
  name: BPCC List Management API v2.0 Calling List API
  slug: open-bright-pattern-calling-list-api
- collection_type: open
  name: Bright Pattern Campaigns API
  slug: open-bright-pattern-campaigns-api
- collection_type: open
  name: Bright Pattern DNC Lists API
  slug: open-bright-pattern-dnc-lists-api
- collection_type: open
  name: BPCC List Management API v2.0 Do Not Call List API
  slug: open-bright-pattern-do-not-call-list-api
- collection_type: open
  name: BPCC List Management API v3.2 Link Groups API
  slug: open-bright-pattern-link-groups-api
- collection_type: open
  name: Bright Pattern Lists API
  slug: open-bright-pattern-lists-api
- collection_type: open
  name: Bright Pattern Methods API
  slug: open-bright-pattern-methods-api
- collection_type: open
  name: BPCC Interaction Content Multichannel Call Recordings API
  slug: open-bright-pattern-multichannel-call-recordings-api
- collection_type: open
  name: BPCC Configuration Phones API
  slug: open-bright-pattern-phones-api
- collection_type: open
  name: BPCC Interaction Content Regular Call Recordings API
  slug: open-bright-pattern-regular-call-recordings-api
- collection_type: open
  name: BPCC SMS/MMS SMS/MMS Messaging API
  slug: open-bright-pattern-sms-mms-messaging-api
- collection_type: open
  name: BPCC Task Routing API
  slug: open-bright-pattern-task-routing-api
- collection_type: open
  name: Bright Pattern Users API
  slug: open-bright-pattern-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/bright-pattern/plans/bright-pattern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bright-pattern-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bright-pattern/capabilities/bright-pattern-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/bright-pattern-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bright-pattern/mcp/bright-pattern-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bright-pattern-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bright-pattern/agentic-access/bright-pattern-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bright-pattern-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bright-pattern/security/bright-pattern-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bright-pattern-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bright-pattern/security/bright-pattern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-pattern-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bright-pattern/authentication/bright-pattern-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bright-pattern-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightpattern.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.brightpattern.com/latest:Api
- group: docs
  title: ''
  type: Documentation
  url: https://help.brightpattern.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.brightpattern.com/latest:Api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.brightpattern.com/latest:Tutorials-for-admins/API/Access
- group: build
  href: https://artifacts.apis.io/bright-pattern/postman/bright-pattern-postman.yml
  title: ''
  type: Postman
  url: postman/bright-pattern-postman.yml
- group: operate
  title: ''
  type: Support
  url: https://www.brightpattern.com/contact-center-support/
- group: company
  title: ''
  type: Blog
  url: https://www.brightpattern.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightpattern.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ServicePattern
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightpattern.com/call-center-software-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.brightpattern.com/contact-bright-pattern/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightpattern.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightpattern.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.brightpattern.com/compliance/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.brightpattern.com/WhatsNew
- group: docs
  href: https://artifacts.apis.io/bright-pattern/openapi/_original/bright-pattern-list-management-v3-2-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/bright-pattern-list-management-v3-2-openapi.yml
- group: build
  href: https://artifacts.apis.io/bright-pattern/packages/bright-pattern-packages.yml
  title: ''
  type: Packages
  url: packages/bright-pattern-packages.yml
- group: build
  href: https://artifacts.apis.io/bright-pattern/packages/bright-pattern-packages.yml
  title: ''
  type: SDKs
  url: packages/bright-pattern-packages.yml
- group: agent
  href: https://artifacts.apis.io/bright-pattern/well-known/bright-pattern-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bright-pattern-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bright-pattern/llms/bright-pattern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-pattern-llms.txt
- group: design
  href: https://artifacts.apis.io/bright-pattern/conformance/bright-pattern-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bright-pattern-conformance.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/errors/bright-pattern-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bright-pattern-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/lifecycle/bright-pattern-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bright-pattern-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/conventions/bright-pattern-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bright-pattern-conventions.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/conventions/bright-pattern-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bright-pattern-conventions.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/components/bright-pattern-components.yml
  title: ''
  type: Components
  url: components/bright-pattern-components.yml
- group: design
  href: https://artifacts.apis.io/bright-pattern/data-model/bright-pattern-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bright-pattern-data-model.yml
- group: other
  href: https://artifacts.apis.io/bright-pattern/overlays/bright-pattern-list-management-v3-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bright-pattern-list-management-v3-2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bright-pattern/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bright-pattern/terms/bright-pattern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bright-pattern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bright-pattern/privacy/bright-pattern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bright-pattern-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bright-pattern/compliance/bright-pattern-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bright-pattern-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/bright-pattern/data-license/bright-pattern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bright-pattern-data-license.yml
created: '2026-08-08'
description: 'Bright Pattern is a cloud contact center (CCaaS) software company whose omnichannel platform routes voice, IVR, email, chat, SMS/MMS, video and social messenger conversations to agents, with built-in quality management, workforce management, outbound dialing and AI/bot assistance. The platform is multi-tenant: every customer contact center runs on its own tenant hostname, and Bright Pattern exposes nine public REST API families against that tenant — Configuration, SCIM-compliant user provisioning, List Management (v2, v3.0, v3.2), Task Routing, SMS/MMS, Interaction Content (call recordings and metadata), Real-Time Statistics, and the Mobile/Web Messaging APIs (v1 and v2) that back the iOS and Android Mobile SDKs. The public API reference is published as Postman documenter collections linked from the Bright Pattern documentation wiki.'
finops:
- has_sources: true
  method: derived
  name: Bright Pattern Finops
  primary_unit: ''
  service_category: ''
  slug: bright-pattern-finops
  template: true
image: https://www.brightpattern.com/wp-content/uploads/2025/02/Brightpattern-Homepage-Logo.png
layout: provider
modified: '2026-08-08'
name: Bright Pattern
nav: Providers
network: true
overview: 'Bright Pattern publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Calling List API, Campaigns API, and 11 more. Tagged areas include Company, Contact Center, CCaaS, Customer Experience, and Omnichannel.


  The Bright Pattern catalog on APIs.io includes 1 Spectral governance ruleset.


  Bright Pattern''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Bright Pattern Plans Pricing
  plan_count: 4
  slug: bright-pattern-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Bright Pattern API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 7
  slug: bright-pattern-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.83
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 70.8
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/bright-pattern/bright-pattern-2026-08-17T080703.png
security:
- kind: authentication
  name: Bright Pattern Authentication
  slug: bright-pattern-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bright Pattern Domain Security
  slug: bright-pattern-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Bright Pattern Trust Center
  slug: bright-pattern-trust-center
  summary_line: PCI DSS 3.2, SOC 2, HIPAA, GDPR, TCPA
skill_count: 5
skills:
- name: Build a customer-facing web or mobile chat against Bright Pattern
  slug: bright-pattern-embed-web-chat
- name: Export call recordings and interaction metadata for compliance
  slug: bright-pattern-export-recordings
- name: Provision Bright Pattern users over SCIM 2.0
  slug: bright-pattern-provision-users-scim
- name: Queue a CRM task into Bright Pattern and track it to completion
  slug: bright-pattern-queue-crm-task
- name: Load a calling list and run an outbound campaign
  slug: bright-pattern-run-outbound-campaign
slug: bright-pattern
tags:
- Company
- Contact Center
- CCaaS
- Customer Experience
- Omnichannel
- Call Center
- Telephony
- Messaging
- SMS
- Voice
- Customer Service
- Workforce Management
website: https://www.brightpattern.com/
---
