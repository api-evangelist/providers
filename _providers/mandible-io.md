---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_server: documented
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote Model Context Protocol server (streamable HTTP) that lets a verified Mandible member connect their own profile, licenses and credentials, CE hours, cases, spaces, events and files to '
  name: Mandible MCP Server
  slug: mandible-mcp-server
artifact_total: 48
common:
- group: build
  href: https://artifacts.apis.io/mandible-io/integrations/mandible-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mandible-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/mandible-io/rate-limits/mandible-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mandible-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mandible-io/plans/mandible-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mandible-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mandible-io/changelog/mandible-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mandible-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mandible-io/conventions/mandible-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mandible-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mandible-io/authentication/mandible-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mandible-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mandible-io/scopes/mandible-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mandible-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mandible-io/lifecycle/mandible-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mandible-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mandible-io/lifecycle/mandible-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mandible-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mandible-io/conformance/mandible-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mandible-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mandible-io/llms/mandible-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mandible-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mandible-io/well-known/mandible-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mandible-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mandible-io/hosts/mandible-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mandible-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mandible-io/security/mandible-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mandible-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mandible.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://mandible.io/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://mandible.io/help
- group: operate
  title: ''
  type: ChangeLog
  url: https://mandible.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://mandible.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mandible.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mandible.io/apply
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mandible.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mandible.io/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mandible.io/llms.txt
created: '2026-12-25'
description: Mandible, Inc. builds Mandible, one app for licensed dental professionals, residents and dental students. Verified members share de-identified cases, collaborate in private spaces for a practice, dental school course or study club, track continuing education and credentials, find jobs, and use DA-3, an AI assistant that drafts while the clinician confirms. Mandible is a no-PHI platform available on iPhone and iPad, Android, the web and Linux, and it publishes a read-only remote Model Context Protocol server that lets members connect their own licenses, CE hours, spaces and events to AI assistants.
image: https://mandible.io/og-2026-11.png
json_schemas:
- name: export_ce_transcript inputSchema
  property_count: 1
  slug: mandible-io-mcp-export-ce-transcript-input
- name: export_ce_transcript outputSchema
  property_count: 4
  slug: mandible-io-mcp-export-ce-transcript-output
- name: find_colleagues inputSchema
  property_count: 3
  slug: mandible-io-mcp-find-colleagues-input
- name: find_colleagues outputSchema
  property_count: 2
  slug: mandible-io-mcp-find-colleagues-output
- name: get_case inputSchema
  property_count: 2
  slug: mandible-io-mcp-get-case-input
- name: get_case outputSchema
  property_count: 18
  slug: mandible-io-mcp-get-case-output
- name: get_ce_summary inputSchema
  property_count: 1
  slug: mandible-io-mcp-get-ce-summary-input
- name: get_ce_summary outputSchema
  property_count: 9
  slug: mandible-io-mcp-get-ce-summary-output
- name: get_competency_progress inputSchema
  property_count: 0
  slug: mandible-io-mcp-get-competency-progress-input
- name: get_competency_progress outputSchema
  property_count: 4
  slug: mandible-io-mcp-get-competency-progress-output
- name: get_my_profile inputSchema
  property_count: 0
  slug: mandible-io-mcp-get-my-profile-input
- name: get_my_profile outputSchema
  property_count: 17
  slug: mandible-io-mcp-get-my-profile-output
- name: get_renewal_readiness inputSchema
  property_count: 1
  slug: mandible-io-mcp-get-renewal-readiness-input
- name: get_renewal_readiness outputSchema
  property_count: 19
  slug: mandible-io-mcp-get-renewal-readiness-output
- name: get_space inputSchema
  property_count: 1
  slug: mandible-io-mcp-get-space-input
- name: get_space outputSchema
  property_count: 15
  slug: mandible-io-mcp-get-space-output
- name: get_space_roster inputSchema
  property_count: 3
  slug: mandible-io-mcp-get-space-roster-input
- name: get_space_roster outputSchema
  property_count: 6
  slug: mandible-io-mcp-get-space-roster-output
- name: list_ce_entries inputSchema
  property_count: 3
  slug: mandible-io-mcp-list-ce-entries-input
- name: list_ce_entries outputSchema
  property_count: 2
  slug: mandible-io-mcp-list-ce-entries-output
- name: list_events inputSchema
  property_count: 3
  slug: mandible-io-mcp-list-events-input
- name: list_events outputSchema
  property_count: 2
  slug: mandible-io-mcp-list-events-output
- name: list_expiring_credentials inputSchema
  property_count: 1
  slug: mandible-io-mcp-list-expiring-credentials-input
- name: list_expiring_credentials outputSchema
  property_count: 4
  slug: mandible-io-mcp-list-expiring-credentials-output
- name: list_my_cases inputSchema
  property_count: 1
  slug: mandible-io-mcp-list-my-cases-input
- name: list_my_cases outputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-cases-output
- name: list_my_credentials inputSchema
  property_count: 0
  slug: mandible-io-mcp-list-my-credentials-input
- name: list_my_credentials outputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-credentials-output
- name: list_my_files inputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-files-input
- name: list_my_files outputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-files-output
- name: list_my_memberships inputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-memberships-input
- name: list_my_memberships outputSchema
  property_count: 3
  slug: mandible-io-mcp-list-my-memberships-output
- name: list_my_spaces inputSchema
  property_count: 2
  slug: mandible-io-mcp-list-my-spaces-input
- name: list_my_spaces outputSchema
  property_count: 2
  slug: mandible-io-mcp-list-my-spaces-output
- name: list_spaces_i_administer inputSchema
  property_count: 1
  slug: mandible-io-mcp-list-spaces-i-administer-input
- name: list_spaces_i_administer outputSchema
  property_count: 2
  slug: mandible-io-mcp-list-spaces-i-administer-output
- name: lookup_npi inputSchema
  property_count: 1
  slug: mandible-io-mcp-lookup-npi-input
- name: lookup_npi outputSchema
  property_count: 11
  slug: mandible-io-mcp-lookup-npi-output
- name: search_cdt_codes inputSchema
  property_count: 3
  slug: mandible-io-mcp-search-cdt-codes-input
- name: search_cdt_codes outputSchema
  property_count: 2
  slug: mandible-io-mcp-search-cdt-codes-output
layout: provider
mcp_servers:
- description: ''
  name: Mandible MCP Server
  slug: mcp
- description: ''
  name: MCP server (registry-listed remote)
  slug: mcp-server-registry-listed-remote
modified: '2026-12-25'
name: Mandible
nav: Providers
network: true
overview: 'Mandible is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Continuing Education, and Credentialing.


  Mandible''s developer surface includes changelog, authentication, getting-started guide, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Mandible Plans Pricing
  plan_count: 9
  slug: mandible-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Mandible Rate Limits
  slug: mandible-io-rate-limits
scopes:
- name: Mandible Scopes
  scope_count: 6
  slug: mandible-io-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    base: 37.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.4
    catalog_earned_first_party: 20.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mandible Authentication
  slug: mandible-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mandible Domain Security
  slug: mandible-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mandible-io
tags:
- Company
- Dental
- Healthcare
- Continuing Education
- Credentialing
- Professional Network
- Artificial Intelligence
- MCP
website: https://mandible.io/
---
