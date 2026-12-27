---
access_model:
  confidence: high
  label: Freemium — free API plan (300 queries/month) and paid monthly API plans
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://www.mailboxvalidator.com/plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MailboxValidator Agentic Access
  operation_count: 2
  slug: mailboxvalidator-agentic-access
  summary_line: 2 operations
api_count: 3
apis:
- description: Hosted streamable HTTP MCP server exposing email validation, disposable email and free email checks to AI agents, authenticated with the X-API-Key request header.
  name: MailboxValidator MCP Server
  slug: mcp
- baseURL: https://api.mailboxvalidator.com
  baseurl_source: declared
  description: Validates a single email address in real time, checking syntax, domain DNS and MX records, SMTP connectivity, greylisting, catch-all, disposable and free providers, role and high-risk usernames, and r
  name: MailboxValidator Single Email Validation API
  slug: mailboxvalidator-validation-api
- baseURL: https://api.mailboxvalidator.com
  baseurl_source: declared
  description: Checks whether an email address belongs to a free email provider such as a webmail service, so sign-up forms and lead lists can separate free addresses from business ones.
  name: MailboxValidator Free Email Validation API
  slug: mailboxvalidator-free-email-api
- baseURL: https://api.mailboxvalidator.com
  baseurl_source: declared
  description: Checks whether an email address comes from a disposable or temporary email provider, helping block throwaway sign-ups, trial abuse and fraudulent registrations.
  name: MailboxValidator Disposable Email Validation API
  slug: mailboxvalidator-disposable-email-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/vocabulary/mailboxvalidator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailboxvalidator-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailboxvalidator/agentic-access/mailboxvalidator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailboxvalidator-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailboxvalidator/plans/mailboxvalidator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailboxvalidator-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/rules/mailboxvalidator-rules.yml
  title: ''
  type: Spectral
  url: rules/mailboxvalidator-rules.yml
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/conventions/mailboxvalidator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailboxvalidator-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailboxvalidator/authentication/mailboxvalidator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailboxvalidator-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/lifecycle/mailboxvalidator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailboxvalidator-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/errors/mailboxvalidator-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailboxvalidator-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mailboxvalidator/conformance/mailboxvalidator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailboxvalidator-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailboxvalidator/llms/mailboxvalidator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailboxvalidator-llms.txt
- group: build
  href: https://artifacts.apis.io/mailboxvalidator/mcp/mailboxvalidator-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mailboxvalidator-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailboxvalidator/well-known/mailboxvalidator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailboxvalidator-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailboxvalidator/hosts/mailboxvalidator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailboxvalidator-hosts.yml
- group: build
  href: https://artifacts.apis.io/mailboxvalidator/integrations/mailboxvalidator-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mailboxvalidator-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailboxvalidator/vendors/mailboxvalidator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailboxvalidator-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailboxvalidator/packages/mailboxvalidator-packages.yml
  title: ''
  type: Packages
  url: packages/mailboxvalidator-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.mailboxvalidator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mailboxvalidator.com/web-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailboxvalidator.com/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailboxvalidator.com/
- group: other
  title: ''
  type: AIInformation
  url: https://www.mailboxvalidator.com/ai-information
- group: company
  title: ''
  type: Blog
  url: https://www.mailboxvalidator.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailboxvalidator
- group: start
  title: ''
  type: Login
  url: https://www.mailboxvalidator.com/login
- group: build
  title: ''
  type: SDKs
  url: https://www.mailboxvalidator.com/sdk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailboxvalidator.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailboxvalidator.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.mailboxvalidator.com/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.mailboxvalidator.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mailboxvalidator/security/mailboxvalidator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailboxvalidator-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: MailboxValidator is an email validation and verification service from Penang, Malaysia. Its REST APIs on api.mailboxvalidator.com check whether an address is reachable (syntax, DNS and MX, SMTP connectivity, greylisting, disposable and free-provider lists, role and high-risk usernames, a reputation score), flag disposable or free email providers, and return JSON or XML. A hosted MCP server exposes the same checks to AI agents, and bulk list cleaning is sold alongside the API plans.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailboxvalidator.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mailboxvalidator.com over streamable HTTP requiring an API key; 3 tools listed.
  name: MailboxValidator MCP Server
  slug: mailboxvalidator
modified: '2026-12-06'
name: MailboxValidator
nav: Providers
network: true
overview: 'MailboxValidator publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Single Email Validation API, Free Email Validation API, Disposable Email Validation API, and 1 more. Tagged areas include Email, Email Verification, Disposable Email, Fraud Prevention, and Deliverability.


  The MailboxValidator catalog on APIs.io includes 1 Spectral governance ruleset.


  MailboxValidator''s developer surface includes authentication, documentation, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: MailboxValidator Plans Pricing
  plan_count: 6
  slug: mailboxvalidator-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: MailboxValidator API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: mailboxvalidator-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 43.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 30.2
    discoverability: 80.0
    operational_transparency: 11.9
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mailboxvalidator/mailboxvalidator-2026-06-20T184852.png
security:
- kind: authentication
  name: MailboxValidator Authentication
  slug: mailboxvalidator-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MailboxValidator Domain Security
  slug: mailboxvalidator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailboxvalidator
tags:
- Email
- Email Verification
- Disposable Email
- Fraud Prevention
- Deliverability
- MCP
- Public APIs
website: https://www.mailboxvalidator.com/
---
