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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 3
  name: WarmySender Agentic Access
  operation_count: 97
  slug: warmysender-com-agentic-access
  summary_line: 97 operations · 64 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Campaigns API from WarmySender, for campaigns.
  name: WarmySender Campaigns API
  slug: warmysender-com-campaigns-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Enrollments API from WarmySender, for enrollments.
  name: WarmySender Enrollments API
  slug: warmysender-com-enrollments-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Identity API from WarmySender, for identity.
  name: WarmySender Identity API
  slug: warmysender-com-identity-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Inbox API from WarmySender, for inbox.
  name: WarmySender Inbox API
  slug: warmysender-com-inbox-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Jobs API from WarmySender, for jobs.
  name: WarmySender Jobs API
  slug: warmysender-com-jobs-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Mailboxes API from WarmySender, for mailboxes.
  name: WarmySender Mailboxes API
  slug: warmysender-com-mailboxes-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Prospects API from WarmySender, for prospects.
  name: WarmySender Prospects API
  slug: warmysender-com-prospects-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Replies API from WarmySender, for replies.
  name: WarmySender Replies API
  slug: warmysender-com-replies-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Sent emails API from WarmySender, for sent emails.
  name: WarmySender Sent emails API
  slug: warmysender-com-sent-emails-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Suppressions API from WarmySender, for suppressions.
  name: WarmySender Suppressions API
  slug: warmysender-com-suppressions-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Verification API from WarmySender, for verification.
  name: WarmySender Verification API
  slug: warmysender-com-verification-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Warmup API from WarmySender, for warmup.
  name: WarmySender Warmup API
  slug: warmysender-com-warmup-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from WarmySender, for webhooks.
  name: WarmySender Webhooks API
  slug: warmysender-com-webhooks-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Workspace API from WarmySender, for workspace.
  name: WarmySender Workspace API
  slug: warmysender-com-workspace-api
- baseURL: https://warmysender.com/api/v1
  baseurl_source: declared
  description: The Linked In API from WarmySender, for linked in.
  name: WarmySender Linked In API
  slug: warmysender-com-linked-in-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/warmysender-com/capabilities/warmysender-com-capability-edges.yml
  title: WarmySender Business Capability Map
  type: CapabilityMap
  url: capabilities/warmysender-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/warmysender-com/agentic-access/warmysender-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warmysender-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/rules/warmysender-com-rules.yml
  title: ''
  type: Spectral
  url: rules/warmysender-com-rules.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/vocabulary/warmysender-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warmysender-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/conventions/warmysender-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/warmysender-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/conventions/warmysender-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/warmysender-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/errors/warmysender-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warmysender-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warmysender-com/conformance/warmysender-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warmysender-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warmysender-com/llms/warmysender-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warmysender-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/warmysender-com/well-known/warmysender-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warmysender-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/warmysender-com/hosts/warmysender-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/warmysender-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/warmysender-com/vendors/warmysender-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/warmysender-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://warmysender.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://warmysender.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://warmysender.com/blog/guides
- group: company
  title: ''
  type: Blog
  url: https://warmysender.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://warmysender.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warmysender
- group: auth
  href: https://artifacts.apis.io/warmysender-com/authentication/warmysender-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warmysender-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/warmysender-com/security/warmysender-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warmysender-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warmysender.com/
created: '2026-11-28'
description: WarmySender provides AI‑powered multichannel outreach for B2B teams, offering email warm‑up, cold‑email campaigns, LinkedIn and Instagram direct‑message automation, and WhatsApp outreach, all managed through a Model Context Protocol (MCP) server that lets AI agents orchestrate campaigns while respecting platform limits and privacy.
image: https://warmysender.com/og-image-v5.png
layout: provider
modified: '2026-11-28'
name: WarmySender
nav: Providers
network: true
overview: 'WarmySender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Campaigns API, Enrollments API, Identity API, and 12 more. Tagged areas include Artificial Intelligence, Sales, Outreach, B2B, and Marketing.


  The WarmySender catalog on APIs.io includes 1 Spectral governance ruleset.


  WarmySender''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 16 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: WarmySender API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: warmysender-com-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WarmySender Authentication
  slug: warmysender-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WarmySender Domain Security
  slug: warmysender-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: warmysender-com
tags:
- Artificial Intelligence
- Sales
- Outreach
- B2B
- Marketing
website: https://warmysender.com/
---
