---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 246
  human_in_the_loop: 5
  name: Codeberg Agentic Access
  operation_count: 507
  slug: codeberg-agentic-access
  summary_line: 507 operations · 246 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: Server metadata.
  name: Codeberg Miscellaneous API
  phrasing_intents:
  - id: getActionsRun
    intent: Get a running workflow run
    question: How do I fetch the details of a workflow run I'm watching?
  - id: listGitignoresTemplates
    intent: List gitignore templates
    question: What gitignore templates are available for new repos?
  - id: getGitignoreTemplateInfo
    intent: Get a gitignore template
    question: What does a specific gitignore template contain?
  - id: listLabelTemplates
    intent: List label templates
    question: Which label templates exist for issue labels?
  - id: getLabelTemplateInfo
    intent: Get a label template
    question: What labels does a label template include?
  - id: listLicenseTemplates
    intent: List license templates
    question: What open source license templates are available?
  - id: getLicenseTemplateInfo
    intent: Get a license template
    question: What does a specific license template say?
  - id: renderMarkdown
    intent: Render markdown to HTML
    question: How do I preview markdown as HTML in Forgejo?
  phrasing_ops: 14
  slug: codeberg-miscellaneous-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The activitypub API from Codeberg — 11 operation(s) for activitypub.
  name: Codeberg Activitypub API
  phrasing_intents:
  - id: activitypubInstanceActor
    intent: Get the instance actor
    question: What does the instance actor look like for Forgejo ActivityPub?
  - id: activitypubInstanceActorInbox
    intent: Send an ActivityPub object to the instance inbox
    question: How do I send an ActivityPub object to the instance inbox?
  - id: activitypubInstanceActorOutbox
    intent: View the instance outbox
    question: Is the instance outbox empty?
  - id: activitypubRepository
    intent: Get a repository's actor
    question: What is the ActivityPub actor for a repository?
  - id: activitypubRepositoryInbox
    intent: Send an ActivityPub object to a repository inbox
    question: How do I send an ActivityPub object to a repository's inbox?
  - id: activitypubRepositoryOutbox
    intent: View a repository's outbox
    question: Is a repository's outbox empty?
  - id: activitypubPerson
    intent: Get a user's actor
    question: What is the ActivityPub actor for a user?
  - id: activitypubPersonActivityNote
    intent: Get a user's activity object
    question: How do I fetch a specific activity object of a user?
  phrasing_ops: 11
  slug: codeberg-activitypub-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The admin API from Codeberg — 34 operation(s) for admin.
  name: Codeberg Admin API
  phrasing_intents:
  - id: getAdminRunners
    intent: List all action runners
    question: Which runners are registered on my Forgejo instance?
  - id: registerAdminRunner
    intent: Register a global runner
    question: How do I register a new runner for the whole instance?
  - id: adminGetActionRunJobs
    intent: List action run jobs
    question: What action jobs are currently running or queued?
  - id: adminGetRunnerRegistrationToken
    intent: Get a runner registration token
    question: How do I get a token to register a new runner?
  - id: getAdminRunner
    intent: Get an action runner
    question: What is the status of a specific runner?
  - id: deleteAdminRunner
    intent: Delete an action runner
    question: How do I unregister a runner from the instance?
  - id: adminCronList
    intent: List cron tasks
    question: Which cron tasks are scheduled on the instance?
  - id: adminCronRun
    intent: Run a cron task
    question: How do I trigger a cron task on demand?
  phrasing_ops: 51
  slug: codeberg-admin-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The issue API from Codeberg — 33 operation(s) for issue.
  name: Codeberg Issue API
  phrasing_intents:
  - id: issueSearchIssues
    intent: Search issues across repos
    question: How do I find issues across every repository I have access to?
  - id: issueListIssues
    intent: List a repository's issues
    question: How do I list the open issues in one repository?
  - id: issueCreateIssue
    intent: Create an issue in a repository
    question: How do I open a new issue in a repository?
  - id: issueGetRepoComments
    intent: List all issue comments in a repo
    question: How do I see every comment made on issues across a repository?
  - id: issueGetComment
    intent: Get one issue comment
    question: How do I read a single comment on an issue?
  - id: issueDeleteComment
    intent: Delete an issue comment
    question: How do I delete a comment on an issue?
  - id: issueEditComment
    intent: Edit an issue comment
    question: How do I edit the text of a comment on an issue?
  - id: issueListIssueCommentAttachments
    intent: List attachments on an issue comment
    question: How do I see the files attached to a comment on an issue?
  phrasing_ops: 67
  slug: codeberg-issue-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The notification API from Codeberg — 4 operation(s) for notification.
  name: Codeberg Notification API
  phrasing_intents:
  - id: notifyGetList
    intent: List my notification threads
    question: Which notification threads have I received?
  - id: notifyReadList
    intent: Mark all my notifications read
    question: How do I mark every notification on my account as read?
  - id: notifyNewAvailable
    intent: Check for unread notifications
    question: Do I have any unread notifications?
  - id: notifyGetThread
    intent: Get a notification thread
    question: How do I read the messages in one notification thread?
  - id: notifyReadThread
    intent: Mark a notification thread read
    question: How do I mark a single notification thread as read?
  - id: notifyGetRepoList
    intent: List a repo's notification threads
    question: Which notifications have been sent about a particular repository?
  - id: notifyReadRepoList
    intent: Mark a repo's notifications read
    question: How do I mark all notifications on a repository as read?
  phrasing_ops: 7
  slug: codeberg-notification-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The organization API from Codeberg — 42 operation(s) for organization.
  name: Codeberg Organization API
  phrasing_intents:
  - id: createOrgRepoDeprecated
    intent: Create a repository in an organization (deprecated)
    question: Is there an older deprecated way to create a repo in an organization?
  - id: orgGetAll
    intent: List all organizations
    question: Which organizations exist on Forgejo?
  - id: orgCreate
    intent: Create an organization
    question: How do I create a new organization?
  - id: orgGet
    intent: Get an organization
    question: What are the details of a particular organization?
  - id: orgDelete
    intent: Delete an organization
    question: How do I delete an organization?
  - id: orgEdit
    intent: Edit an organization
    question: Can I change an organization's website or visibility?
  - id: getOrgRunners
    intent: List an organization's actions runners
    question: Which actions runners does my organization have?
  - id: registerOrgRunner
    intent: Register an organization-level runner
    question: How do I register a new runner for my organization?
  phrasing_ops: 69
  slug: codeberg-organization-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The package API from Codeberg — 5 operation(s) for package.
  name: Codeberg Package API
  phrasing_intents:
  - id: listPackages
    intent: List a user's packages
    question: Which packages does a user have in Forgejo?
  - id: linkPackage
    intent: Link a package to a repository
    question: How do I attach a package to a repository?
  - id: unlinkPackage
    intent: Unlink a package from a repository
    question: How do I detach a package from its repository?
  - id: getPackage
    intent: Get a package version
    question: What files does a specific package version contain?
  - id: deletePackage
    intent: Delete a package version
    question: How do I remove an old package version?
  - id: listPackageFiles
    intent: List a package's files
    question: Which files are in a package version?
  phrasing_ops: 6
  slug: codeberg-package-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The repository API from Codeberg — 126 operation(s) for repository.
  name: Codeberg Repository API
  slug: codeberg-repository-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The settings API from Codeberg — 4 operation(s) for settings.
  name: Codeberg Settings API
  phrasing_intents:
  - id: getGeneralAPISettings
    intent: Get Forgejo's API settings
    question: What API settings are configured on this Forgejo instance?
  - id: getGeneralAttachmentSettings
    intent: Get Forgejo's attachment settings
    question: What attachment settings are configured on this Forgejo instance?
  - id: getGeneralRepositorySettings
    intent: Get Forgejo's repository settings
    question: What repository settings are configured on this Forgejo instance?
  - id: getGeneralUISettings
    intent: Get Forgejo's UI settings
    question: What UI settings are configured on this Forgejo instance?
  phrasing_ops: 4
  slug: codeberg-settings-api
- baseURL: https://codeberg.org/api/v1
  baseurl_source: declared
  description: The user API from Codeberg — 54 operation(s) for user.
  name: Codeberg User API
  phrasing_intents:
  - id: userGetCurrent
    intent: Get the signed-in user
    question: Who am I signed in as on Forgejo?
  - id: getUserRunners
    intent: List my user-level action runners
    question: Which action runners do I own?
  - id: registerUserRunner
    intent: Register a user-level action runner
    question: How do I register a runner for my own user account?
  - id: userSearchRunJobs
    intent: Search my action jobs
    question: Which of my action jobs carry a given label?
  - id: userGetRunnerRegistrationToken
    intent: Get a user runner registration token
    question: Where do I get a token to register a runner for my user account?
  - id: getUserRunner
    intent: Get one of my user runners
    question: What are the details of a runner I own?
  - id: deleteUserRunner
    intent: Delete a user-level runner
    question: How do I remove a runner from my user account?
  - id: updateUserSecret
    intent: Set a user-level secret
    question: How do I store a secret value for my user account?
  phrasing_ops: 80
  slug: codeberg-user-api
artifact_total: 26
collections:
- collection_type: open
  name: Codeberg API (Forgejo) Git Content API
  slug: open-codeberg-git-content-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Issues API
  slug: open-codeberg-issues-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Miscellaneous API
  slug: open-codeberg-miscellaneous-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Organizations API
  slug: open-codeberg-organizations-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Pull Requests API
  slug: open-codeberg-pull-requests-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Releases API
  slug: open-codeberg-releases-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Repositories API
  slug: open-codeberg-repositories-api
- collection_type: open
  name: Codeberg API (Forgejo) Git Content Users API
  slug: open-codeberg-users-api
- collection_type: open
  name: Codeberg API (Forgejo)
  slug: open-codeberg
common:
- group: other
  href: https://artifacts.apis.io/codeberg/capabilities/codeberg-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/codeberg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codeberg/agentic-access/codeberg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeberg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codeberg/security/codeberg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeberg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codeberg/authentication/codeberg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeberg-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgejo/forgejo
- group: other
  title: ''
  type: Fediverse
  url: https://social.anoxinon.de/@codeberg
- group: company
  title: ''
  type: Website
  url: https://codeberg.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codeberg.org
- group: commercial
  href: https://artifacts.apis.io/codeberg/plans/codeberg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeberg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codeberg/rate-limits/codeberg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeberg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codeberg/finops/codeberg-finops.yml
  title: ''
  type: FinOps
  url: finops/codeberg-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.codeberg.org/
created: '2026-07-12'
description: Codeberg is a community-run, non-profit platform for hosting Git repositories and collaborating on free and open source software, operated by the Codeberg e.V. association in Germany. It runs on Forgejo (a community fork of Gitea) and exposes the Forgejo/Gitea-compatible REST API at https://codeberg.org/api/v1 for repositories, issues, pull requests, releases, Git content, users, and organizations. Access is free and donation-funded; requests authenticate with a personal access token or OAuth2.
finops:
- has_sources: true
  method: generated
  name: Codeberg Finops
  primary_unit: ''
  service_category: Developer Tools and Code Hosting
  slug: codeberg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codeberg.png
layout: provider
modified: '2026-07-12'
name: Codeberg
nav: Providers
network: true
overview: 'Codeberg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Miscellaneous API, Activitypub API, Admin API, and 7 more. Tagged areas include Code Hosting, Version Control, Git Hosting, Repositories, and Pull Requests.


  The Codeberg catalog on APIs.io includes 1 Spectral governance ruleset.


  Codeberg''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Codeberg Plans Pricing
  plan_count: 2
  slug: codeberg-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Codeberg Rate Limits
  slug: codeberg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Codeberg API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 15
  slug: codeberg-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 47.4
      derived: 0
      marker_coverage: 52.6
      total: 19
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/codeberg/codeberg-2026-07-25T205910.png
security:
- kind: authentication
  name: Codeberg Authentication
  slug: codeberg-authentication
  summary_line: apiKey/basic/oauth2 · 3 schemes
- kind: domain-security
  name: Codeberg Domain Security
  slug: codeberg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: codeberg
tags:
- Code Hosting
- Version Control
- Git Hosting
- Repositories
- Pull Requests
- Issue Tracking
- Open Source
- Forgejo
- Non-Profit
website: https://codeberg.org
---
