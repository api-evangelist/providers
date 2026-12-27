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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 2
  name: Unitpost Agentic Access
  operation_count: 259
  slug: unitpost-com-agentic-access
  summary_line: 259 operations · 152 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Unified email and SMS API platform
  name: Unitpost API
  slug: unitpost-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Create and revoke the API keys your integrations authenticate with. Each key has a scope: `full`, `sending`, `read_only`, or an explicit `capabilities` list (paid plans for `read_only` and custom list'
  name: Unitpost API keys API
  slug: unitpost-com-api-keys-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Brand Kit profiles (voice, labeled colors, pinned library graphics, core pages) for on-brand template authoring, as Settings → Brand has them. Reading takes `templates:read`; every write (create, edit
  name: Unitpost Brand kits API
  slug: unitpost-com-brand-kits-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: The look marketing emails' footer and the hosted unsubscribe page share, with the same options as Settings → Brand, and the logo. Writes need `branding:write`, which no key preset includes.
  name: Unitpost Branding API
  slug: unitpost-com-branding-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: One-to-many sends to a segment or an inline recipient list. Draft, validate, schedule, send, pause, resume, and cancel — with a pre-send report that catches problems before anything goes out.
  name: Unitpost Campaigns API
  slug: unitpost-com-campaigns-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Define the typed custom attributes (text, number, date, …) your contacts carry — usable in templates as per-recipient variables.
  name: Unitpost Contact fields API
  slug: unitpost-com-contact-fields-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Manage the people you email. Create and update contacts one at a time or import thousands in the background, with standard and custom field values that templates can reference as variables.
  name: Unitpost Contacts API
  slug: unitpost-com-contacts-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: The domains you send from. Add a domain, publish its DNS records, verify it, and manage its tracking and TLS defaults — sending is blocked until the domain verifies.
  name: Unitpost Domains API
  slug: unitpost-com-domains-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Work your inbox as conversations: list and read them, mark them read, report spam, block a sender, reply or forward, and delete a conversation, as Emails → Received does in the dashboard.'
  name: Unitpost Email threads API
  slug: unitpost-com-email-threads-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Send, schedule, retrieve, and cancel transactional email. Send one email or a batch of up to 100, track each message's delivery lifecycle, and pull aggregate deliverability stats for your workspace.
  name: Unitpost Emails API
  slug: unitpost-com-emails-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Hand the API a file for one purpose, then use it by `file_id`: SMS opt-in evidence and company documents, images for templates and branding. From a URL, as base64, or with an upload session (a presign'
  name: Unitpost Files API
  slug: unitpost-com-files-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Read email your receiving-enabled domains have received — list messages, retrieve full bodies, and download attachments via short-lived signed URLs.
  name: Unitpost Inbound emails API
  slug: unitpost-com-inbound-emails-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Background jobs for operations too large for one request — a custom-field delete or rename over thousands of contacts. Such a call answers `202` with a job; follow it here until it finishes.
  name: Unitpost Jobs API
  slug: unitpost-com-jobs-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: The images your templates embed. Upload from a URL, as base64, or as a file (`file_id`); a template takes an image's `path` (`/img/…`). A delete is refused while something uses the image, unless you f
  name: Unitpost Library images API
  slug: unitpost-com-library-images-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'For platforms that give each customer a workspace: an organization key creates, lists, closes and restores the organization''s workspaces and mints their keys, and registers webhook endpoints that rece'
  name: Unitpost Organizations API
  slug: unitpost-com-organizations-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Named groups of contacts used to target campaigns. Segments decide who a campaign goes to; topics (below) decide what recipients can opt out of.
  name: Unitpost Segments API
  slug: unitpost-com-segments-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Send transactional and marketing SMS, and track each message''s delivery lifecycle. Marketing sends require recipient consent and honor recipient-local quiet hours. Included on paid plans: on the free '
  name: Unitpost SMS API
  slug: unitpost-com-sms-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: What your workspace pays for SMS every month. Buying a carrier resource is an SMS quote, then its confirm.
  name: Unitpost SMS billing API
  slug: unitpost-com-sms-billing-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Marketing SMS to a segment from a published SMS template. Draft → send now or schedule, with pause, resume, cancel and reschedule. Sends run the same checks as the dashboard; consent and recipient-loc
  name: Unitpost SMS campaigns API
  slug: unitpost-com-sms-campaigns-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Where and how people opt in to your texts; a messaging program points at one.
  name: Unitpost SMS consent setups API
  slug: unitpost-com-sms-consent-setups-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'What your SMS registrations are built from: the reusable purpose, opt-in, help and stop copy and sample messages a registration copies when a person submits it. Writing a program never changes a regis'
  name: Unitpost SMS messaging programs API
  slug: unitpost-com-sms-messaging-programs-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Buy carrier resources by API: quote (`sms:manage`, nothing charged), show the person the price, then confirm with the quote''s single-use token and an `Idempotency-Key` (`sms:purchase`, which no key pr'
  name: Unitpost SMS quotes API
  slug: unitpost-com-sms-quotes-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Carrier registrations and their review state. Submitting a 10DLC one is an SMS quote, then its confirm.
  name: Unitpost SMS registrations API
  slug: unitpost-com-sms-registrations-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Reusable plain-text SMS bodies with per-recipient `{{variables}}`. Draft → published like email templates; only published templates can be sent by an SMS campaign.
  name: Unitpost SMS templates API
  slug: unitpost-com-sms-templates-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: The numbers a template's test text may go to besides the simulator. Adding and verifying one happens in the dashboard (a code is texted to the phone).
  name: Unitpost SMS test numbers API
  slug: unitpost-com-sms-test-numbers-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: SMS subscription categories recipients can opt out of, independent from email topics. STOP still opts a number out of every SMS.
  name: Unitpost SMS topics API
  slug: unitpost-com-sms-topics-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Address-level send blocks — the hard "never email this address" list. Combines engine-written bounce/complaint entries, your own additions, and read-only Unitpost-wide blocks.
  name: Unitpost Suppressions API
  slug: unitpost-com-suppressions-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Reusable email HTML with per-recipient `{{variables}}` filled at send time. The dashboard visual editor is a separate surface and still uses the structured document internally.
  name: Unitpost Templates API
  slug: unitpost-com-templates-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Subscription categories (e.g. Promotions) recipients can opt out of without leaving your list, independent of segment membership. Scope a campaign to a topic and opted-out contacts are skipped automat
  name: Unitpost Topics API
  slug: unitpost-com-topics-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'Your workspace''s current billing-period usage: emails sent, and on paid plans the dollar sending wallet (monthly allowance, spend, purchased credit, overage) in integer USD cents. Spend caps: the mont'
  name: Unitpost Usage API
  slug: unitpost-com-usage-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: Register HTTPS endpoints that receive signed event deliveries (delivered, bounced, opened, clicked, …). The signing secret is returned once on create; verify the signature on every delivery.
  name: Unitpost Webhooks API
  slug: unitpost-com-webhooks-api
- baseURL: https://www.unitpost.com/api/v1
  baseurl_source: declared
  description: 'The workspace''s name and image (writes need `branding:write`), who is calling (`GET /whoami`, any credential), and the activity log (`GET /activity`, `activity:read`: no key preset includes it).'
  name: Unitpost Workspace API
  slug: unitpost-com-workspace-api
artifact_total: 46
asyncapis:
- description: ''
  name: Unitpost Com Webhooks
  slug: unitpost-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/unitpost-com/capabilities/unitpost-com-capability-edges.yml
  title: Unitpost Business Capability Map
  type: CapabilityMap
  url: capabilities/unitpost-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unitpost-com/agentic-access/unitpost-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unitpost-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/unitpost-com/rate-limits/unitpost-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unitpost-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unitpost-com/plans/unitpost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unitpost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/rules/unitpost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unitpost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/json-ld/unitpost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unitpost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unitpost-com/vocabulary/unitpost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unitpost-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unitpost-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/asyncapi/unitpost-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unitpost-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/data-model/unitpost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unitpost-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/unitpost-com/changelog/unitpost-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unitpost-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/conventions/unitpost-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unitpost-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/conventions/unitpost-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unitpost-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.unitpost.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/unitpost-com/authentication/unitpost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unitpost-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/errors/unitpost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unitpost-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unitpost-com/conformance/unitpost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unitpost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unitpost-com/llms/unitpost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitpost-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/unitpost-com/well-known/unitpost-com-unitpost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unitpost-com-unitpost-security.txt
- group: auth
  href: https://artifacts.apis.io/unitpost-com/well-known/unitpost-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unitpost-com-security.txt
- group: agent
  href: https://artifacts.apis.io/unitpost-com/well-known/unitpost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unitpost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unitpost-com/hosts/unitpost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unitpost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unitpost-com/vendors/unitpost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unitpost-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.unitpost.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitpost.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.unitpost.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unitpost.com/
- group: start
  title: ''
  type: Sandbox
  url: https://www.unitpost.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitpost.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unitpost.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.unitpost.com/news
- group: start
  title: ''
  type: Login
  url: https://www.unitpost.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.unitpost.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.unitpost.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.unitpost.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.unitpost.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/unitpost-com/security/unitpost-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unitpost-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unitpost-com/security/unitpost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitpost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitpost.com/
created: '2026-11-27'
description: Unitpost provides a unified email and SMS API platform for developers and AI agents, offering transactional and marketing messaging, automation workflows, and a full suite of tools including webhooks, SMTP relay, and AI‑driven content generation. The service includes a free tier with 5,000 emails per month, scalable pricing, and extensive documentation for integration across multiple programming languages.
image: https://www.unitpost.com/opengraph-image.png?opengraph-image.3r_b28t_tkb02.png
jsonld:
- class_count: 120
  name: Unitpost Com Context
  property_count: 305
  slug: unitpost-com-context
layout: provider
modified: '2026-11-27'
name: Unitpost
nav: Providers
network: true
overview: 'Unitpost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including API keys API, Brand kits API, Branding API, and 29 more. Tagged areas include Email, SMS, Automation, and AI Agents.


  The Unitpost catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Unitpost''s developer surface includes changelog, authentication, support, sandbox, pricing, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: Unitpost Plans Pricing
  plan_count: 4
  slug: unitpost-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Unitpost Rate Limits
  slug: unitpost-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Unitpost API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 10
  slug: unitpost-com-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 60.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.49
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 43.6
    discoverability: 76.8
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Unitpost Authentication
  slug: unitpost-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unitpost Domain Security
  slug: unitpost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unitpost Vulnerability Disclosure
  slug: unitpost-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: unitpost-com-create-and-retrieve-contact
  slug: unitpost-com-create-and-retrieve-contact
  url: https://artifacts.apis.io/unitpost-com/skills/unitpost-com-create-and-retrieve-contact.md
- name: unitpost-com-create-and-send-campaign
  slug: unitpost-com-create-and-send-campaign
  url: https://artifacts.apis.io/unitpost-com/skills/unitpost-com-create-and-send-campaign.md
- name: unitpost-com-manage-workspace
  slug: unitpost-com-manage-workspace
  url: https://artifacts.apis.io/unitpost-com/skills/unitpost-com-manage-workspace.md
- name: unitpost-com-send-email
  slug: unitpost-com-send-email
  url: https://artifacts.apis.io/unitpost-com/skills/unitpost-com-send-email.md
- name: unitpost-com-webhook-setup-and-test
  slug: unitpost-com-webhook-setup-and-test
  url: https://artifacts.apis.io/unitpost-com/skills/unitpost-com-webhook-setup-and-test.md
slug: unitpost-com
tags:
- Email
- SMS
- Automation
- AI Agents
website: https://unitpost.com/
---
