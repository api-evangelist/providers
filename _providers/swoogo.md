---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 0
  name: Swoogo Agentic Access
  operation_count: 183
  slug: swoogo-agentic-access
  summary_line: 183 operations · 108 acting
api_count: 1
apis:
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: OAuth2 client-credentials token exchange.
  name: Swoogo Authentication API
  slug: swoogo-authentication-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Organization-level CRM contacts and contact fields.
  name: Swoogo Contacts API
  slug: swoogo-contacts-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Events and their fields, questions, websites, folders, and badges.
  name: Swoogo Events API
  slug: swoogo-events-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Attendees, check-in, groups, session registration, and types.
  name: Swoogo Registrants API
  slug: swoogo-registrants-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Agenda sessions, locations, fees, attendance, and scans.
  name: Swoogo Sessions API
  slug: swoogo-sessions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Speakers and their session assignments.
  name: Swoogo Speakers API
  slug: swoogo-speakers-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Apply to Attend lets organizers require registrants to be approved before they can complete registration for a restricted event. Registrants who apply are placed in `pending` status; these endpoints a
  name: Swoogo Apply to Attend API
  slug: swoogo-apply-to-attend-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage contacts who have submitted to a call for speakers program.
  name: Swoogo Call for Speaker Contacts API
  slug: swoogo-call-for-speaker-contacts-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage reviews of call for speaker submissions.
  name: Swoogo Call for Speaker Reviews API
  slug: swoogo-call-for-speaker-reviews-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage speaker submissions to a call for speakers program.
  name: Swoogo Call for Speaker Submissions API
  slug: swoogo-call-for-speaker-submissions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View custom field definitions for contacts.
  name: Swoogo Contact Fields API
  slug: swoogo-contact-fields-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage individual items within a data list.
  name: Swoogo Data List Items API
  slug: swoogo-data-list-items-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Data lists store reusable sets of key-value options used in custom fields (e.g., dropdown choices, checkbox options). Manage lists and their items.
  name: Swoogo Data Lists API
  slug: swoogo-data-lists-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Discount codes provide percentage or absolute discounts on registration fees. Codes can have capacity limits, group size requirements, and apply-to-all or selective targeting. Codes can be cloned to c
  name: Swoogo Discount Codes API
  slug: swoogo-discount-codes-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage event badges. Generate badge PDFs for registrants.
  name: Swoogo Event Badges API
  slug: swoogo-event-badges-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage custom fields on events. Create, update, and delete event-level custom field definitions.
  name: Swoogo Event Fields API
  slug: swoogo-event-fields-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View event folders used to organize events in the Swoogo dashboard.
  name: Swoogo Event Folders API
  slug: swoogo-event-folders-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View event questions configured for registration forms.
  name: Swoogo Event Questions API
  slug: swoogo-event-questions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View websites associated with events.
  name: Swoogo Event Websites API
  slug: swoogo-event-websites-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Upload, retrieve, and delete images associated with resources (registrants, speakers, sponsors, etc.).
  name: Swoogo Images API
  slug: swoogo-images-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Invitation lists are curated groups of contacts used for targeted event invitations and access control. Manage lists and their contact memberships.
  name: Swoogo Invitation Lists API
  slug: swoogo-invitation-lists-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage pricing for packages, including early bird rates.
  name: Swoogo Package Fees API
  slug: swoogo-package-fees-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Packages define pricing tiers for event registration. A package specifies the fee amount, early bird pricing, and which sessions or features are included. Registrants select a package during registrat
  name: Swoogo Packages API
  slug: swoogo-packages-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View pages associated with event websites.
  name: Swoogo Pages API
  slug: swoogo-pages-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage group registration assignments. Add or remove registrants from registration groups.
  name: Swoogo Registrant Groups API
  slug: swoogo-registrant-groups-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View the audit trail for changes to registrant line items.
  name: Swoogo Registrant Line Item Audits API
  slug: swoogo-registrant-line-item-audits-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View itemized financial line items for registrant orders, including fees, taxes, and discounts.
  name: Swoogo Registrant Line Items API
  slug: swoogo-registrant-line-items-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage waitlist entries for sessions that are at capacity. Add or remove waitlist positions.
  name: Swoogo Registrant Session Waitlists API
  slug: swoogo-registrant-session-waitlists-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage which sessions a registrant is enrolled in. Add or remove session assignments.
  name: Swoogo Registrant Sessions API
  slug: swoogo-registrant-sessions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Registration types (reg types) define categories of attendees for an event — such as "Attendee", "Exhibitor", or "VIP". Each reg type can have its own capacity, naming, and group size constraints.
  name: Swoogo Registrant Types API
  slug: swoogo-registrant-types-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: The registration audit endpoints return time-bounded snapshots of registrant status changes for compliance and reporting. Both event_id and start_time are required to scope results.
  name: Swoogo Registration Audit API
  slug: swoogo-registration-audit-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Track and manage session attendance records for registrants.
  name: Swoogo Session Attendance API
  slug: swoogo-session-attendance-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage pricing for individual sessions, including early bird rates.
  name: Swoogo Session Fees API
  slug: swoogo-session-fees-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage custom fields on sessions. Create, update, and delete session-level custom field definitions.
  name: Swoogo Session Fields API
  slug: swoogo-session-fields-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage physical or virtual locations where sessions take place. Locations can be assigned to sessions and include name, capacity, and address information.
  name: Swoogo Session Locations API
  slug: swoogo-session-locations-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Record and manage check-in scans for session attendance.
  name: Swoogo Session Scans API
  slug: swoogo-session-scans-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage the association between speakers and sessions. Assign or remove speakers from sessions.
  name: Swoogo Speaker Sessions API
  slug: swoogo-speaker-sessions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: View sponsor attendance records for events.
  name: Swoogo Sponsor Attendance API
  slug: swoogo-sponsor-attendance-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Manage custom fields on sponsors. Create, update, and delete sponsor-level custom field definitions.
  name: Swoogo Sponsor Fields API
  slug: swoogo-sponsor-fields-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Sponsors are organizations or individuals providing support for events. Sponsors have profile data, custom fields, and optional attendance tracking.
  name: Swoogo Sponsors API
  slug: swoogo-sponsors-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Tracks group related sessions into thematic categories (e.g., "Technical", "Business", "Keynotes"). Registrants can filter sessions by track.
  name: Swoogo Tracks API
  slug: swoogo-tracks-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Transactions record financial activity for registrants — payments, refunds, and credits. Supports offline payment types (credit card, wire transfer, check, cash, etc.) and integration with payment gat
  name: Swoogo Transactions API
  slug: swoogo-transactions-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Organize webhooks into groups for easier management. A webhook group contains one or more webhooks that share common configuration.
  name: Swoogo Webhook Groups API
  slug: swoogo-webhook-groups-api
- baseURL: https://api.swoogo.com/api/v1
  baseurl_source: declared
  description: Configure HTTP callbacks that fire when resources are created, updated, or deleted. Webhooks support JSON and form-encoded payloads, custom headers, and retry logic.
  name: Swoogo Webhooks API
  slug: swoogo-webhooks-api
artifact_total: 84
collections:
- collection_type: open
  name: Swoogo Authentication API
  slug: open-swoogo-authentication-api
- collection_type: open
  name: Swoogo Authentication Contacts API
  slug: open-swoogo-contacts-api
- collection_type: open
  name: Swoogo Authentication Events API
  slug: open-swoogo-events-api
- collection_type: open
  name: Swoogo Authentication Registrants API
  slug: open-swoogo-registrants-api
- collection_type: open
  name: Swoogo Authentication Sessions API
  slug: open-swoogo-sessions-api
- collection_type: open
  name: Swoogo Authentication Speakers API
  slug: open-swoogo-speakers-api
- collection_type: open
  name: Swoogo API
  slug: open-swoogo
common:
- group: other
  href: https://artifacts.apis.io/swoogo/capabilities/swoogo-capability-edges.yml
  title: Swoogo Business Capability Map
  type: CapabilityMap
  url: capabilities/swoogo-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/swoogo/rules/swoogo-rules.yml
  title: ''
  type: Spectral
  url: rules/swoogo-rules.yml
- group: design
  href: https://artifacts.apis.io/swoogo/json-ld/swoogo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swoogo-context.jsonld
- group: design
  href: https://artifacts.apis.io/swoogo/vocabulary/swoogo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swoogo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swoogo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swoogo/data-model/swoogo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swoogo-data-model.yml
- group: design
  href: https://artifacts.apis.io/swoogo/conventions/swoogo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swoogo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://swoogo.events/security-compliance/
- group: operate
  href: https://artifacts.apis.io/swoogo/lifecycle/swoogo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/swoogo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swoogo/lifecycle/swoogo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swoogo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swoogo/errors/swoogo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swoogo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swoogo/conformance/swoogo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swoogo-conformance.yml
- group: other
  href: https://artifacts.apis.io/swoogo/overlays/swoogo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swoogo-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/swoogo/llms/swoogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swoogo-llms.txt
- group: other
  href: https://artifacts.apis.io/swoogo/a2a/swoogo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swoogo-a2a.yml
- group: build
  href: https://artifacts.apis.io/swoogo/mcp/swoogo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/swoogo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/swoogo/mcp/swoogo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swoogo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swoogo/well-known/swoogo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swoogo-well-known.yml
- group: other
  href: https://artifacts.apis.io/swoogo/hosts/swoogo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swoogo-hosts.yml
- group: build
  href: https://artifacts.apis.io/swoogo/integrations/swoogo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/swoogo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swoogo/vendors/swoogo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swoogo-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://swoogo.events/support/
- group: auth
  title: ''
  type: Security
  url: https://swoogo.events/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swoogo.events/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://swoogo.events/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://swoogo.events/media/
- group: company
  title: ''
  type: Blog
  url: https://swoogo.events/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.swoogo.com/mcp/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swoogo
- group: company
  title: ''
  type: BlogRSS
  url: https://swoogo.events/feed/
- group: agent
  href: https://artifacts.apis.io/swoogo/agentic-access/swoogo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swoogo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swoogo/security/swoogo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swoogo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/swoogo/security/swoogo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swoogo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swoogo/security/swoogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swoogo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swoogo/authentication/swoogo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swoogo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swoogo
- group: company
  title: ''
  type: Website
  url: https://swoogo.events
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.swoogo.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.swoogo.com/api-reference/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://swoogo.readme.io/docs/authentication
- group: start
  title: ''
  type: SignUp
  url: https://swoogo.events/pricing
- group: commercial
  href: https://artifacts.apis.io/swoogo/plans/swoogo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swoogo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swoogo/rate-limits/swoogo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swoogo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swoogo/finops/swoogo-finops.yml
  title: ''
  type: FinOps
  url: finops/swoogo-finops.yml
- group: other
  href: https://artifacts.apis.io/swoogo/compliance/swoogo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/swoogo-compliance.yml
created: '2026-07-05'
description: Swoogo is an event management and event registration platform for building event websites, registration forms, agendas, and badges across in-person, virtual, and hybrid events. Swoogo exposes a documented public REST API at https://api.swoogo.com/api/v1, documented at developer.swoogo.com, secured with OAuth2 client-credentials (bearer tokens that expire every 30 minutes). The API covers events, registrants, sessions, speakers, sponsors, tracks, packages, discount codes, transactions, contacts (CRM), call-for-speakers submissions, invitation lists, and webhooks - roughly 140 endpoints. Access requires a paid Swoogo subscription; API credentials are issued from My Profile > API Credentials in the Swoogo app.
finops:
- has_sources: true
  method: generated
  name: Swoogo Finops
  primary_unit: ''
  service_category: Event Management Software
  slug: swoogo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swoogo.png
json_schemas:
- name: ContactList
  property_count: 2
  slug: swoogo-contact-list
- name: Contact
  property_count: 5
  slug: swoogo-contact
- name: discountCreateRequest
  property_count: 16
  slug: swoogo-discount-create-request
- name: discountResponse
  property_count: 17
  slug: swoogo-discount-response
- name: discountUpdateRequest
  property_count: 14
  slug: swoogo-discount-update-request
- name: EventList
  property_count: 4
  slug: swoogo-event-list
- name: Event
  property_count: 7
  slug: swoogo-event
- name: InvitationListItem
  property_count: 9
  slug: swoogo-invitation-list-item
- name: RegistrantList
  property_count: 2
  slug: swoogo-registrant-list
- name: Registrant
  property_count: 7
  slug: swoogo-registrant
- name: sessionFields
  property_count: 23
  slug: swoogo-session-fields
- name: SessionList
  property_count: 2
  slug: swoogo-session-list
- name: Session
  property_count: 7
  slug: swoogo-session
- name: SpeakerList
  property_count: 2
  slug: swoogo-speaker-list
- name: Speaker
  property_count: 7
  slug: swoogo-speaker
- name: webhookFields
  property_count: 21
  slug: swoogo-webhook-fields
jsonld:
- class_count: 29
  name: Swoogo Context
  property_count: 93
  slug: swoogo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.swoogo.com over streamable HTTP requiring OAuth; 48 tools listed.
  name: Swoogo MCP Server
  slug: swoogo-mcp-server
modified: '2026-11-24'
name: Swoogo
nav: Providers
network: true
overview: 'Swoogo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Authentication API, Contacts API, Events API, and 41 more. Tagged areas include Event Management, Event Registration, Event, Sessions, and Speakers.


  The Swoogo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swoogo''s developer surface includes support, pricing, engineering blog, getting-started guide, authentication, documentation, signup flow, and 38 more developer resources.'
plans:
- name: Swoogo Plans Pricing
  plan_count: 2
  slug: swoogo-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Swoogo Rate Limits
  slug: swoogo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Swoogo API Rules
  rule_count: 71
  severity_counts:
    error: 52
    hint: 0
    info: 6
    warn: 13
  slug: swoogo-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.23
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 58.7
    discoverability: 76.7
    operational_transparency: 50.0
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swoogo/swoogo-2026-08-17T082218.png
security:
- kind: authentication
  name: Swoogo Authentication
  slug: swoogo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Swoogo Domain Security
  slug: swoogo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Swoogo Vulnerability Disclosure
  slug: swoogo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Swoogo Trust Center
  slug: swoogo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 6
skills:
- name: add-speakers-to-sessions
  slug: swoogo-add-speakers-to-sessions
  url: https://artifacts.apis.io/swoogo/skills/swoogo-add-speakers-to-sessions.md
- name: audit-registration-changes
  slug: swoogo-audit-registration-changes
  url: https://artifacts.apis.io/swoogo/skills/swoogo-audit-registration-changes.md
- name: check-in-attendees
  slug: swoogo-check-in-attendees
  url: https://artifacts.apis.io/swoogo/skills/swoogo-check-in-attendees.md
- name: register-an-attendee
  slug: swoogo-register-an-attendee
  url: https://artifacts.apis.io/swoogo/skills/swoogo-register-an-attendee.md
- name: review-apply-to-attend-applications
  slug: swoogo-review-apply-to-attend-applications
  url: https://artifacts.apis.io/swoogo/skills/swoogo-review-apply-to-attend-applications.md
- name: subscribe-to-registration-webhooks
  slug: swoogo-subscribe-to-registration-webhooks
  url: https://artifacts.apis.io/swoogo/skills/swoogo-subscribe-to-registration-webhooks.md
slug: swoogo
tags:
- Event Management
- Event Registration
- Event
- Sessions
- Speakers
- Attendees
- Software-as-a-Service
website: https://swoogo.events
---
