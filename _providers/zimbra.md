---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SOAP API (XML and JSON encodings) for Zimbra Collaboration — account, mail, and admin operations, POSTed to /service/soap on a Zimbra deployment. Self-hosted, so the base host is per-deployment; the r
  name: Zimbra SOAP API
  slug: zimbra-soap-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.zimbra.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.zimbra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zimbra.com/product/zimbra-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://files.zimbra.com/docs/soap_api/
- group: company
  title: ''
  type: Blog
  url: https://blog.zimbra.com/
- group: operate
  title: ''
  type: Support
  url: https://support.zimbra.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zimbra
- group: start
  title: ''
  type: SignUp
  url: https://www.zimbra.com/connect/forms/?form=trial-license
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zimbra.com/product/licenses-and-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synacor.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/zimbra/packages/zimbra-packages.yml
  title: ''
  type: Packages
  url: packages/zimbra-packages.yml
- group: build
  href: https://artifacts.apis.io/zimbra/packages/zimbra-packages.yml
  title: ''
  type: SDKs
  url: packages/zimbra-packages.yml
- group: auth
  href: https://artifacts.apis.io/zimbra/authentication/zimbra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zimbra-authentication.yml
- group: design
  href: https://artifacts.apis.io/zimbra/conventions/zimbra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zimbra-conventions.yml
- group: design
  href: https://artifacts.apis.io/zimbra/lifecycle/zimbra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zimbra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zimbra/conformance/zimbra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zimbra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zimbra/llms/zimbra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zimbra-llms.txt
- group: auth
  href: https://artifacts.apis.io/zimbra/security/zimbra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zimbra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zimbra/security/zimbra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zimbra-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://wiki.zimbra.com/wiki/Security_Center
created: '2026-07-17'
description: Zimbra is an open-source email and collaboration platform serving more than 200 million users worldwide, offering email, calendar, contacts, tasks, group chat, file storage (Briefcase), and an in-browser office suite. It is deployed self-hosted (on-premises, private cloud, or regional data center) to give organizations full data sovereignty over their communications. Zimbra's programmatic surface is a SOAP API (account, mail, and admin namespaces) wrapped by a first-party GraphQL/JavaScript client (@zimbra/api-client); it also speaks the IMAP, POP3, SMTP, CalDAV, CardDAV, and Exchange ActiveSync standards. There is no public OpenAPI/REST contract. Backed by Redpoint Ventures; added to the API Evangelist network from a VC-portfolio lead and enriched from Zimbra's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zimbra.png
layout: provider
modified: '2026-10-06'
name: Zimbra
nav: Providers
network: true
overview: 'Zimbra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Collaboration, Calendar, Messaging, and Open Source.


  Zimbra''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 23.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 38.4
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 26.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zimbra/zimbra-2026-09-02T171743.png
security:
- kind: authentication
  name: Zimbra Authentication
  slug: zimbra-authentication
  summary_line: soap-auth-token/preauth/oauth2 · 4 schemes
- kind: domain-security
  name: Zimbra Domain Security
  slug: zimbra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zimbra Vulnerability Disclosure
  slug: zimbra-vulnerability-disclosure
  summary_line: no policy recorded
slug: zimbra
tags:
- Email
- Collaboration
- Calendar
- Messaging
- Open Source
- SOAP
- GraphQL
- Productivity
website: https://www.zimbra.com/
---
