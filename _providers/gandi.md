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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Gandi Agentic Access
  operation_count: 35
  slug: gandi-agentic-access
  summary_line: 35 operations · 18 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The Gandi Certificate API allows you to manage SSL/TLS certificates.
  name: Gandi Certificate API
  slug: certificate
- description: The Gandi Email API allows you to manage email accounts and mailboxes.
  name: Gandi Email API
  slug: email
- description: The Gandi Billing API allows you to manage account billing information.
  name: Gandi Billing API
  slug: billing
- description: The Gandi Organization API allows you to manage organizations and users.
  name: Gandi Organization API
  slug: organization
- description: The Gandi Web Hosting API allows you to manage Simple Hosting instances.
  name: Gandi Web Hosting API
  slug: simplehosting
- description: The GandiCloud VPS API allows you to manage virtual private servers.
  name: Gandi Cloud VPS API
  slug: gandicloud
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Manage domain authorization codes.
  name: Gandi Authorization API
  slug: gandi-authorization-api
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Check domain name availability and pricing.
  name: Gandi Availability API
  slug: gandi-availability-api
- baseURL: https://api.gandi.net/v5/livedns
  baseurl_source: contract
  description: Manage DNSSEC keys for a domain.
  name: Gandi DNSSEC API
  slug: gandi-dnssec-api
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Manage domains.
  name: Gandi Domains API
  slug: gandi-domains-api
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Domain ownership changes.
  name: Gandi Ownership API
  slug: gandi-ownership-api
- baseURL: https://api.gandi.net/v5/livedns
  baseurl_source: contract
  description: Manage DNS records for a domain.
  name: Gandi Records API
  slug: gandi-records-api
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Manage automatic renewal.
  name: Gandi Renewal API
  slug: gandi-renewal-api
- baseURL: https://api.gandi.net/v5/domain
  baseurl_source: declared
  description: Trademark claim information.
  name: Gandi Trademark API
  slug: gandi-trademark-api
- baseURL: https://api.gandi.net/v5/livedns
  baseurl_source: contract
  description: Manage TSIG keys for zone transfers.
  name: Gandi TSIG API
  slug: gandi-tsig-api
- baseURL: https://api.gandi.net/v5/livedns
  baseurl_source: contract
  description: Utility endpoints for record types.
  name: Gandi Utilities API
  slug: gandi-utilities-api
- baseURL: https://api.gandi.net/v5/livedns
  baseurl_source: contract
  description: Manage AXFR zone transfer settings.
  name: Gandi Zone Transfers API
  slug: gandi-zone-transfers-api
artifact_total: 37
collections:
- collection_type: open
  name: Gandi Domain Authorization API
  slug: open-gandi-authorization-api
- collection_type: open
  name: Gandi Domain Authorization Availability API
  slug: open-gandi-availability-api
- collection_type: open
  name: Gandi Domain Authorization DNSSEC API
  slug: open-gandi-dnssec-api
- collection_type: open
  name: Gandi Domain Authorization Domains API
  slug: open-gandi-domains-api
- collection_type: open
  name: Gandi Domain Authorization Ownership API
  slug: open-gandi-ownership-api
- collection_type: open
  name: Gandi Domain Authorization Records API
  slug: open-gandi-records-api
- collection_type: open
  name: Gandi Domain Authorization Renewal API
  slug: open-gandi-renewal-api
- collection_type: open
  name: Gandi Domain Authorization Trademark API
  slug: open-gandi-trademark-api
- collection_type: open
  name: Gandi Domain Authorization TSIG API
  slug: open-gandi-tsig-api
- collection_type: open
  name: Gandi Domain Authorization Utilities API
  slug: open-gandi-utilities-api
- collection_type: open
  name: Gandi Domain Authorization Zone Transfers API
  slug: open-gandi-zone-transfers-api
common:
- group: commercial
  href: https://artifacts.apis.io/gandi/plans/gandi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gandi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gandi/rate-limits/gandi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gandi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gandi/finops/gandi-finops.yml
  title: ''
  type: FinOps
  url: finops/gandi-finops.yml
- group: agent
  href: https://artifacts.apis.io/gandi/agentic-access/gandi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gandi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gandi/security/gandi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gandi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gandi/security/gandi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gandi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gandi/authentication/gandi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gandi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gandi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gandi
- group: company
  title: ''
  type: Website
  url: https://www.gandi.net/
- group: docs
  title: ''
  type: Documentation
  url: https://api.gandi.net/docs/reference/
- group: start
  title: ''
  type: Sandbox
  url: https://api.sandbox.gandi.net/docs/
- group: company
  title: ''
  type: Blog
  url: https://news.gandi.net/en/feed
created: '2025-02-09'
description: Gandi is a domain name registrar and web hosting provider. The Gandi v5 Public API exposes domain management, LiveDNS, certificates, email, organization, billing, and hosting capabilities for programmatic use.
finops:
- has_sources: true
  method: generated
  name: Gandi Finops
  primary_unit: ''
  service_category: Domain Registrar & DNS
  slug: gandi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gandi.png
json_structures:
- name: Gandi Structure
  property_count: 0
  slug: gandi-structure
layout: provider
modified: '2026-05-19'
name: Gandi
nav: Providers
network: true
overview: 'Gandi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Authorization API, Availability API, DNSSEC API, and 14 more. Tagged areas include DNS, Domains, Domain Registrar, Email, and Hosting.


  The Gandi catalog on APIs.io includes 1 Spectral governance ruleset.


  Gandi''s developer surface includes authentication, documentation, sandbox, engineering blog, and 9 more developer resources.'
plans:
- name: Gandi Plans Pricing
  plan_count: 2
  slug: gandi-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Gandi Rate Limits
  slug: gandi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Gandi API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: gandi-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gandi/gandi-2026-06-20T181644.png
security:
- kind: authentication
  name: Gandi Authentication
  slug: gandi-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Gandi Domain Security
  slug: gandi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gandi Vulnerability Disclosure
  slug: gandi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gandi
tags:
- DNS
- Domains
- Domain Registrar
- Email
- Hosting
- Certificates
website: https://www.gandi.net/
---
