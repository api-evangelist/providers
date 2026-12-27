---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 3
  name: wakato-io Agentic Access
  operation_count: 163
  slug: wakato-io-agentic-access
  summary_line: 163 operations · 93 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Ads API from wakato-io — 3 operation(s) for ads.
  name: wakato-io Ads API
  slug: wakato-io-ads-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Agent Mail API from wakato-io — 7 operation(s) for agent mail.
  name: wakato-io Agent Mail API
  slug: wakato-io-agent-mail-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Agents with a Reach API from wakato-io — 2 operation(s) for agents with a reach.
  name: wakato-io Agents with a Reach API
  slug: wakato-io-agents-with-a-reach-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Apps API from wakato-io — 7 operation(s) for apps.
  name: wakato-io Apps API
  slug: wakato-io-apps-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Assets API from wakato-io — 4 operation(s) for assets.
  name: wakato-io Assets API
  slug: wakato-io-assets-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: Saved segments (lists) of your **Contacts**, used to target campaigns and messages across any channel. Audiences are part of Contacts (managed at `/spaces/:spaceId/contacts/audiences`) — not a separat
  name: wakato-io Audiences API
  slug: wakato-io-audiences-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Automations API from wakato-io — 2 operation(s) for automations.
  name: wakato-io Automations API
  slug: wakato-io-automations-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Blog API from wakato-io — 5 operation(s) for blog.
  name: wakato-io Blog API
  slug: wakato-io-blog-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Booking Pages API from wakato-io — 3 operation(s) for booking pages.
  name: wakato-io Booking Pages API
  slug: wakato-io-booking-pages-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Bookings API from wakato-io — 3 operation(s) for bookings.
  name: wakato-io Bookings API
  slug: wakato-io-bookings-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Calendar API from wakato-io — 2 operation(s) for calendar.
  name: wakato-io Calendar API
  slug: wakato-io-calendar-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: People and companies in your space — the foundation everything else attaches to. Segment and target your contacts with **Audiences** and **Tags**, both managed under Contacts.
  name: wakato-io Contacts API
  slug: wakato-io-contacts-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: 'Presentation decks: slides of HTML and CSS in a 1280×720 frame, pictures and video from the space''s Assets, speaker notes, a link per person and who watched it how far. Uses the decks scope.'
  name: wakato-io Decks API
  slug: wakato-io-decks-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Documents API from wakato-io — 2 operation(s) for documents.
  name: wakato-io Documents API
  slug: wakato-io-documents-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: What happens in your space (a new order, a booking, a form reply…) sent to your system as signed webhooks, or kept as a feed you pull. Uses the automations scope.
  name: wakato-io Events API
  slug: wakato-io-events-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Finance API from wakato-io — 2 operation(s) for finance.
  name: wakato-io Finance API
  slug: wakato-io-finance-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Forms API from wakato-io — 4 operation(s) for forms.
  name: wakato-io Forms API
  slug: wakato-io-forms-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Integrations API from wakato-io — 1 operation(s) for integrations.
  name: wakato-io Integrations API
  slug: wakato-io-integrations-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Meet API from wakato-io — 1 operation(s) for meet.
  name: wakato-io Meet API
  slug: wakato-io-meet-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Messaging API from wakato-io — 4 operation(s) for messaging.
  name: wakato-io Messaging API
  slug: wakato-io-messaging-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Pages API from wakato-io — 4 operation(s) for pages.
  name: wakato-io Pages API
  slug: wakato-io-pages-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Phone API from wakato-io — 8 operation(s) for phone.
  name: wakato-io Phone API
  slug: wakato-io-phone-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Secrets API from wakato-io — 1 operation(s) for secrets.
  name: wakato-io Secrets API
  slug: wakato-io-secrets-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Social API from wakato-io — 5 operation(s) for social.
  name: wakato-io Social API
  slug: wakato-io-social-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Tables API from wakato-io — 15 operation(s) for tables.
  name: wakato-io Tables API
  slug: wakato-io-tables-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Tasks API from wakato-io — 3 operation(s) for tasks.
  name: wakato-io Tasks API
  slug: wakato-io-tasks-api
- baseURL: https://api.wakato.io/functions/v1/space-api
  baseurl_source: declared
  description: The Wallet API from wakato-io — 2 operation(s) for wallet.
  name: wakato-io Wallet API
  slug: wakato-io-wallet-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/wakato-io/capabilities/wakato-io-capability-edges.yml
  title: wakato-io Business Capability Map
  type: CapabilityMap
  url: capabilities/wakato-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wakato-io/mcp/wakato-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/wakato-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wakato-io/agentic-access/wakato-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wakato-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wakato-io/plans/wakato-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wakato-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/rules/wakato-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wakato-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/json-ld/wakato-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wakato-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/wakato-io/vocabulary/wakato-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wakato-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/data-model/wakato-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wakato-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/wakato-io/cli/wakato-io-cli.yml
  title: ''
  type: CLI
  url: cli/wakato-io-cli.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/conventions/wakato-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wakato-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wakato-io/authentication/wakato-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wakato-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/errors/wakato-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wakato-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wakato-io/conformance/wakato-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wakato-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wakato-io/llms/wakato-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wakato-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wakato-io/well-known/wakato-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wakato-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wakato-io/hosts/wakato-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wakato-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wakato-io/vendors/wakato-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wakato-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/wakato-io/packages/wakato-io-packages.yml
  title: ''
  type: SDKs
  url: packages/wakato-io-packages.yml
- group: build
  href: https://artifacts.apis.io/wakato-io/packages/wakato-io-packages.yml
  title: ''
  type: Packages
  url: packages/wakato-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/wakato-io/security/wakato-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakato-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wakato.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wakato.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.wakato.io/developers/reference/contacts
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wakato.io/developers/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wakato.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wakato.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wakato.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.wakato.io/help
- group: commercial
  href: https://artifacts.apis.io/wakato-io/terms/wakato-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wakato-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wakato-io/privacy/wakato-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wakato-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wakato-io/eligibility/wakato-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wakato-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wakato-io/ai-preferences/wakato-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wakato-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wakato-io/data-license/wakato-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wakato-io-data-license.yml
created: '2026-10-30'
description: Wakato provides an all‑in‑one AI‑driven business platform that consolidates website, shop, inbox, phone, ads, social media, email, calendar and bookkeeping into a single account. Users can launch AI‑built websites, apps, and commerce solutions on their own domain, with automated marketing, customer support, and financial management, all managed through intuitive AI agents.
finops:
- has_sources: true
  method: derived
  name: wakato-io Finops
  primary_unit: seat
  service_category: ''
  slug: wakato-io-finops
  template: false
image: https://www.wakato.io/og-image.png
jsonld:
- class_count: 1
  name: Wakato Io Context
  property_count: 1
  slug: wakato-io-context
layout: provider
modified: '2026-10-30'
name: wakato-io
nav: Providers
network: true
overview: 'wakato-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Ads API, Agent Mail API, Agents with a Reach API, and 24 more. Tagged areas include Artificial Intelligence, Business Platform, No-Code, Automation, and Software-as-a-Service.


  The wakato-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  wakato-io''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, support, and 26 more developer resources.'
plans:
- name: wakato-io Plans Pricing
  plan_count: 3
  slug: wakato-io-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: wakato-io API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: wakato-io-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.09
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wakato-io/wakato-io-2026-11-03T150010.png
security:
- kind: authentication
  name: wakato-io Authentication
  slug: wakato-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: wakato-io Domain Security
  slug: wakato-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wakato-io
tags:
- Artificial Intelligence
- Business Platform
- No-Code
- Automation
- Software-as-a-Service
website: https://wakato.io/
---
