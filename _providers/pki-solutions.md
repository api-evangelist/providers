---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pki-solutions/well-known/pki-solutions-pkisolutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pki-solutions-pkisolutions-security.txt
- group: design
  href: https://artifacts.apis.io/pki-solutions/conformance/pki-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pki-solutions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pki-solutions/llms/pki-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pki-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/pki-solutions/well-known/pki-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pki-solutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/pki-solutions/hosts/pki-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pki-solutions-hosts.yml
- group: build
  href: https://artifacts.apis.io/pki-solutions/integrations/pki-solutions-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pki-solutions-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pki-solutions/vendors/pki-solutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pki-solutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pki-solutions/security/pki-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pki-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pkisolutions.com
- group: company
  title: ''
  type: Blog
  url: https://www.pkisolutions.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pkisolutions.com/pricing-and-refund-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pkisolutions.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pkisolutions.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://pkisolutions.atlassian.net/servicedesk/customer/portals
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PKISolutions
- group: start
  title: ''
  type: Login
  url: https://platform.pkisolutions.com/#login
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PKISolutions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pki-solutions/
- group: operate
  title: ''
  type: Contact
  url: https://www.pkisolutions.com/contact/
coverage:
  checked: '2026-12-23'
  detail: PKI Solutions sells PKI Spotlight and PKI consulting/training through demo requests and negotiated engagements; its WordPress site and sitemap carry no API reference or developer docs, and the only machine interfaces on its hosts are an OAuth-gated WordPress MCP endpoint (401) advertised by its protected-resource metadata and a WooCommerce training store.
  evidence:
  - status: 200
    url: https://www.pkisolutions.com/pki-spotlight/
  - status: 200
    url: https://www.pkisolutions.com/sitemap_index.xml
  - status: 401
    url: https://www.pkisolutions.com/wp-json/mcp/mcp-oauth-server
  - status: 200
    url: https://www.pkisolutions.com/pricing-and-refund-policies/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PKI Solutions LLC is a Portland, Oregon company specializing in Microsoft public key infrastructure (AD CS). It sells PKI Spotlight, a PKI posture management and observability platform that monitors certificate authorities, CRLs, OCSP responders, HSMs and public CA accounts and forwards events to Splunk, syslog or email, alongside PKI assessments, advisory and implementation services, and PKI training courses. It publishes open-source AD CS tooling on GitHub, including the ADCS.CertMod.Managed NuGet framework for CA policy and exit modules, but no public developer API.
image: https://www.pkisolutions.com/wp-content/uploads/home-page-og-img-1200x630-1.jpg
layout: provider
modified: '2026-12-23'
name: PKI Solutions
nav: Providers
network: true
overview: 'PKI Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PKI, Certificates, Security, and Identity.


  PKI Solutions'' developer surface includes engineering blog, pricing, support, YouTube channel, and 15 more developer resources.'
plans:
- name: PKI Solutions Plans Pricing
  plan_count: 0
  slug: pki-solutions-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: PKI Solutions Rate Limits
  slug: pki-solutions-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PKI Solutions Domain Security
  slug: pki-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pki-solutions
tags:
- Company
- PKI
- Certificates
- Security
- Identity
- Cryptography
- Observability
- Microsoft
website: https://www.pkisolutions.com
---
