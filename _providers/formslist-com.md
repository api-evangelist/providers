---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://formslist.com/api/v1
  baseurl_source: declared
  description: Form backend as a service with instant no-auth provisioning and authenticated management.
  name: FormsList API
  slug: formslist-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: APIReference
  url: https://formslist.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/formslist-com/plans/formslist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formslist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formslist-com/conformance/formslist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formslist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formslist-com/llms/formslist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formslist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formslist-com/well-known/formslist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formslist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formslist-com/hosts/formslist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formslist-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formslist.com/glossary/webhook
- group: start
  title: ''
  type: Login
  url: https://formslist.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formslist.com/for-teams/developers
- group: auth
  href: https://artifacts.apis.io/formslist-com/security/formslist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formslist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formslist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://formslist.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://formslist.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://formslist.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formslist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formslist.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://formslist.com/blog
created: '2026-11-08'
description: FormsList provides a form backend as a service that receives, processes, and stores HTML form submissions without requiring server‑side code. Developers point a form’s action attribute to a FormsList endpoint and get submissions delivered via email, Slack, Discord, webhooks, Google Sheets, Notion, Airtable and other integrations, with built‑in spam protection. The service offers free, Pro and Business plans for personal projects, freelancers, startups, teams and agencies.
image: https://formslist.com/opengraph-image?ac4d845a3edc7d71
layout: provider
modified: '2026-11-08'
name: FormsList
nav: Providers
network: true
overview: 'FormsList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Form Backend, Developer Tools, Spam Protection, Integration, and Software-as-a-Service.


  FormsList''s developer surface includes API reference, documentation, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: FormsList Plans Pricing
  plan_count: 4
  slug: formslist-com-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 34.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 30.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/formslist-com/formslist-com-2026-12-08T210512.png
security:
- kind: domain-security
  name: FormsList Domain Security
  slug: formslist-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: formslist-com
tags:
- Form Backend
- Developer Tools
- Spam Protection
- Integration
- Software-as-a-Service
website: https://formslist.com/
---
