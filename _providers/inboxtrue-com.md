---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: InboxTrue Agentic Access
  operation_count: 2
  slug: inboxtrue-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agents.inboxtrue.com
  baseurl_source: declared
  description: The Email API from InboxTrue — 1 operation(s) for email.
  name: InboxTrue Email API
  slug: inboxtrue-com-email-api
- baseURL: https://agents.inboxtrue.com
  baseurl_source: declared
  description: The Zeroclick API from InboxTrue — 1 operation(s) for zeroclick.
  name: InboxTrue Zeroclick API
  slug: inboxtrue-com-zeroclick-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/inboxtrue-com/capabilities/inboxtrue-com-capability-edges.yml
  title: InboxTrue Business Capability Map
  type: CapabilityMap
  url: capabilities/inboxtrue-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inboxtrue-com/agentic-access/inboxtrue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inboxtrue-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/inboxtrue-com/plans/inboxtrue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inboxtrue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inboxtrue-com/rules/inboxtrue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inboxtrue-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/inboxtrue-com/authentication/inboxtrue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inboxtrue-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/inboxtrue-com/errors/inboxtrue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inboxtrue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inboxtrue-com/conformance/inboxtrue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inboxtrue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inboxtrue-com/llms/inboxtrue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxtrue-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/inboxtrue-com/well-known/inboxtrue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inboxtrue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/inboxtrue-com/hosts/inboxtrue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inboxtrue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inboxtrue-com/vendors/inboxtrue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inboxtrue-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://inboxtrue.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inboxtrue.com/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://inboxtrue.com/#developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.inboxtrue.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inboxtrue
- group: auth
  href: https://artifacts.apis.io/inboxtrue-com/security/inboxtrue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxtrue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxtrue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://inboxtrue.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://inboxtrue.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inboxtrue.com/privacy
created: '2026-11-12'
description: InboxTrue provides email verification services, allowing users to validate email addresses individually or in bulk, even on catch‑all domains. The platform returns a verdict and supporting signals, offering free single checks and up to 1,000 free bulk validations each month. It targets developers and businesses needing reliable email hygiene for sign‑ups, newsletters, and outreach, emphasizing privacy and accuracy.
image: https://inboxtrue.com/brand/inboxtrue-social.png
layout: provider
modified: '2026-11-12'
name: InboxTrue
nav: Providers
network: true
overview: 'InboxTrue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Email API and Zeroclick API. Tagged areas include Company, Email Verification, Software-as-a-Service, and Developer Tools.


  The InboxTrue catalog on APIs.io includes 1 Spectral governance ruleset.


  InboxTrue''s developer surface includes authentication, getting-started guide, documentation, signup flow, and 17 more developer resources.'
plans:
- name: InboxTrue Plans Pricing
  plan_count: 7
  slug: inboxtrue-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: InboxTrue API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inboxtrue-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 31.4
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inboxtrue-com/inboxtrue-com-2026-12-08T220250.png
security:
- kind: authentication
  name: InboxTrue Authentication
  slug: inboxtrue-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InboxTrue Domain Security
  slug: inboxtrue-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inboxtrue-com
tags:
- Company
- Email Verification
- Software-as-a-Service
- Developer Tools
website: https://inboxtrue.com/
---
