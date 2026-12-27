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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Single POST endpoint at lastpass.com/enterpriseapi.php that accepts a JSON payload selecting one of many command names (batchadd, batchchange, deluser, disableuser, getuserdata, getsfdata, getreport, '
  name: LastPass Enterprise API
  slug: enterprise-api
- description: Subset of the Enterprise API focused on the user-lifecycle commands - batchadd, batchchange, deluser, disableuser, and getuserdata - used by directory connectors (Active Directory, Entra ID, Okta, Goo
  name: LastPass Provisioning API
  slug: provisioning
- description: SCIM 2.0 endpoint that exposes Users and Groups for directory-based provisioning by Okta, Entra ID, OneLogin, JumpCloud, and Google Cloud Identity. Replaces ad-hoc provisioning calls with a standards-
  name: LastPass SCIM API
  slug: scim
- description: LastPass acts as either a SAML identity provider (IdP) for the cloud apps catalogued in the LastPass App Library or as a service provider (SP) when paired with an external IdP. Endpoints implement SAM
  name: LastPass SAML / SSO Endpoint
  slug: saml
- description: 'Server-side SDK for embedding LastPass MFA (push, biometric, TOTP) into custom cloud or on-prem applications. Wraps the underlying authentication endpoints so developers can add adaptive multi-factor '
  name: LastPass MFA SDK
  slug: mfa-sdk
- description: Reporting-oriented Enterprise API commands (getreport, getuserdata, getsfdata, getevents) that export login activity, shared-folder membership, and admin events for use in SIEMs and audit pipelines.
  name: LastPass Reporting Commands
  slug: reporting
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/lastpass/security/lastpass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastpass-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lastpass
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lastpass
- group: company
  title: ''
  type: Website
  url: https://www.lastpass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.lastpass.com/help/use-the-lastpass-enterprise-api
- group: commercial
  href: https://artifacts.apis.io/lastpass/plans/lastpass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lastpass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lastpass/rate-limits/lastpass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lastpass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lastpass/finops/lastpass-finops.yml
  title: ''
  type: FinOps
  url: finops/lastpass-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.lastpass.com/
created: '2026-05-08'
description: LastPass is a password and identity-management platform offering personal and enterprise vaults, single sign-on, multi-factor authentication, and directory provisioning. The LastPass Enterprise API and Provisioning API let admins programmatically manage users, groups, shared folders, policies, and events. SCIM and SAML endpoints integrate with identity providers; an MFA SDK supports adaptive authentication for custom apps.
finops:
- has_sources: true
  method: generated
  name: LastPass Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: lastpass-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lastpass.png
layout: provider
modified: '2026-09-16'
name: LastPass
nav: Providers
network: true
overview: 'LastPass is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Password Manager, Vault, Identity, and Enterprise.


  LastPass'' developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: LastPass Plans Pricing
  plan_count: 7
  slug: lastpass-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: LastPass Rate Limits
  slug: lastpass-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lastpass/lastpass-2026-06-20T184323.png
security:
- kind: domain-security
  name: LastPass Domain Security
  slug: lastpass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lastpass
tags:
- Security
- Password Manager
- Vault
- Identity
- Enterprise
- SSO
- MFA
- Identity Federation
website: https://www.lastpass.com/
---
