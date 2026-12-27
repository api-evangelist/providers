---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Arketa Agentic Access
  operation_count: 42
  slug: arketa-agentic-access
  summary_line: 42 operations · 6 acting
api_count: 2
apis:
- description: Read-only Model Context Protocol servers over Streamable HTTP. The Help Center server (help.arketa.com/mcp) is public with no sign-in; the studio reporting connector (reporting-mcp.arketa.com/mcp) req
  name: Arketa MCP Servers
  slug: mcp-servers
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Classes API from Arketa, for classes.
  name: Arketa Classes API
  slug: arketa-classes-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Clients API from Arketa, for clients.
  name: Arketa Clients API
  slug: arketa-clients-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: Published pages and blog posts as JSON.
  name: Arketa Content API
  slug: arketa-content-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: 'Indexes agents should read first: llms.txt, sitemap, feed, this spec.'
  name: Arketa Discovery API
  slug: arketa-discovery-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Locations API from Arketa, for locations.
  name: Arketa Locations API
  slug: arketa-locations-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: Every public page as clean markdown.
  name: Arketa Markdown mirrors API
  slug: arketa-markdown-mirrors-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: 'Studio data. Base URL https://us-central1-sutra-prod.cloudfunctions.net/partnerApi/v0. API key required. Reference: https://sutrafitness.github.io/api-docs/'
  name: Arketa Partner API
  slug: arketa-partner-api-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Purchases API from Arketa, for purchases.
  name: Arketa Purchases API
  slug: arketa-purchases-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Referrals API from Arketa, for referrals.
  name: Arketa Referrals API
  slug: arketa-referrals-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Reservations API from Arketa, for reservations.
  name: Arketa Reservations API
  slug: arketa-reservations-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The Rooms API from Arketa, for rooms.
  name: Arketa Rooms API
  slug: arketa-rooms-api
- baseURL: https://www.arketa.com
  baseurl_source: declared
  description: The same content over GraphQL.
  name: Arketa Graph QL API
  slug: arketa-graph-ql-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/arketa/agentic-access/arketa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arketa-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arketa/rate-limits/arketa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arketa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arketa/plans/arketa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arketa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arketa/rules/arketa-rules.yml
  title: ''
  type: Spectral
  url: rules/arketa-rules.yml
- group: design
  href: https://artifacts.apis.io/arketa/json-ld/arketa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arketa-context.jsonld
- group: design
  href: https://artifacts.apis.io/arketa/vocabulary/arketa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arketa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arketa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arketa/data-model/arketa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arketa-data-model.yml
- group: design
  href: https://artifacts.apis.io/arketa/components/arketa-components.yml
  title: ''
  type: Components
  url: components/arketa-components.yml
- group: design
  href: https://artifacts.apis.io/arketa/conventions/arketa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arketa-conventions.yml
- group: start
  href: https://artifacts.apis.io/arketa/sandbox/arketa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/arketa-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/arketa/lifecycle/arketa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arketa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arketa/lifecycle/arketa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arketa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arketa/errors/arketa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arketa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arketa/conformance/arketa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arketa-conformance.yml
- group: other
  href: https://artifacts.apis.io/arketa/overlays/arketa-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arketa-partner-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/arketa/llms/arketa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arketa-llms.txt
- group: build
  href: https://artifacts.apis.io/arketa/mcp/arketa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/arketa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arketa/mcp/arketa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arketa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arketa/well-known/arketa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arketa-well-known.yml
- group: other
  href: https://artifacts.apis.io/arketa/hosts/arketa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arketa-hosts.yml
- group: build
  href: https://artifacts.apis.io/arketa/integrations/arketa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arketa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arketa/vendors/arketa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arketa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arketa/authentication/arketa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arketa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arketa/security/arketa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arketa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arketa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.arketa.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.arketa.com/developers.md
- group: docs
  title: ''
  type: APIReference
  url: https://sutrafitness.github.io/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.arketa.com/getting-started/welcome
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.arketa.com/getting-started/welcome
- group: operate
  title: ''
  type: Support
  url: https://www.arketa.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.arketa.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://www.arketa.com/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sutrafitness
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arketa.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.arketa.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arketa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arketa.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arketa.com/legal/privacy
- group: company
  title: ''
  type: AboutUs
  url: https://www.arketa.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.arketa.com/careers
- group: build
  title: ''
  type: Integrations
  url: https://www.arketa.com/integrations-partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arketa
- group: other
  title: ''
  type: X
  url: https://x.com/arketafitness
created: '2026-12-09'
description: Arketa (legal entity Sutra Fitness, Inc., backed by Y Combinator) builds booking, payments and marketing software for boutique fitness and wellness studios, covering classes and appointments, memberships, branded apps and websites, payroll, marketing automations and reporting. For developers it publishes a Partner API that gives a studio REST access to its own data (locations, classes, clients, purchases, reservations), a website content API with an OpenAPI spec, llms.txt and markdown mirrors, and read-only MCP servers for its Help Center and studio reporting.
image: https://storage.googleapis.com/sutra-dev-website-media/opengraph.png
json_schemas:
- name: Class
  property_count: 13
  slug: arketa-class
- name: Client
  property_count: 10
  slug: arketa-client
- name: CreateReservationWithNewClient
  property_count: 5
  slug: arketa-create-reservation-with-new-client
- name: Purchase
  property_count: 11
  slug: arketa-purchase
- name: Referral
  property_count: 7
  slug: arketa-referral
- name: Reservation
  property_count: 11
  slug: arketa-reservation
- name: SiteBlogPost
  property_count: 11
  slug: arketa-site-blog-post
- name: SitePage
  property_count: 9
  slug: arketa-site-page
jsonld:
- class_count: 28
  name: Arketa Context
  property_count: 94
  slug: arketa-context
layout: provider
mcp_servers:
- description: 'Arketa documents two read-only Model Context Protocol servers over Streamable HTTP: a public Help Center server and a sign-in-gated studio reporting connector. A third endpoint, https://www.arketa.com'
  name: Arketa MCP Servers
  slug: arketa-mcp-servers
modified: '2026-12-09'
name: Arketa
nav: Providers
network: true
overview: 'Arketa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Classes API, Clients API, Content API, and 10 more. Tagged areas include Company, Fitness, Wellness, Studio Management, and Booking.


  The Arketa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arketa''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: Arketa Plans Pricing
  plan_count: 3
  slug: arketa-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Arketa Rate Limits
  slug: arketa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Arketa API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 5
  slug: arketa-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 19.5
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 80.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Arketa Authentication
  slug: arketa-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Arketa Domain Security
  slug: arketa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: book-a-client-into-a-class
  slug: arketa-book-a-client-into-a-class
  url: https://artifacts.apis.io/arketa/skills/arketa-book-a-client-into-a-class.md
- name: check-in-or-cancel-a-reservation
  slug: arketa-check-in-or-cancel-a-reservation
  url: https://artifacts.apis.io/arketa/skills/arketa-check-in-or-cancel-a-reservation.md
- name: read-website-content
  slug: arketa-read-website-content
  url: https://artifacts.apis.io/arketa/skills/arketa-read-website-content.md
- name: review-client-purchases
  slug: arketa-review-client-purchases
  url: https://artifacts.apis.io/arketa/skills/arketa-review-client-purchases.md
slug: arketa
tags:
- Company
- Fitness
- Wellness
- Studio Management
- Booking
- Payments
- Scheduling
- Marketing Automation
- MCP
website: https://www.arketa.com
---
